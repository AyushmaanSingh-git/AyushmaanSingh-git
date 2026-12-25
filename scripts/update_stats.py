#!/usr/bin/env python3
"""Refresh live GitHub stats into scripts/stats_data.json and regenerate SVGs.

Uses only Python stdlib + GITHUB_TOKEN / GH_TOKEN environment variable.
"""

from __future__ import annotations

import collections
import datetime
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = Path(__file__).resolve().parent / "stats_data.json"
USERNAME = os.environ.get("GITHUB_LOGIN", "AyushmaanSingh-git")
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    location
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    repositories(first: 50, privacy: PUBLIC, orderBy: {field: UPDATED_AT, direction: DESC}) {
      nodes {
        name
        isFork
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
    }
  }
}
"""

LANG_COLORS = {
    "Swift": "#c4a482",
    "JavaScript": "#9e2a2b",
    "TypeScript": "#b58562",
    "Python": "#ebe2d3",
    "CSS": "#8f7a68",
    "HTML": "#6e5c4e",
    "C": "#a89888",
    "C++": "#967259",
    "Shell": "#7d7062",
}


def api_request(url: str, token: str, payload: dict | None = None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "User-Agent": "profile-telemetry-updater",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        if not raw or resp.status == 202:
            return []
        return json.loads(raw.decode("utf-8"))


def main() -> None:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN or GH_TOKEN to run update_stats.py")

    gql = api_request(
        "https://api.github.com/graphql",
        token,
        {"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}},
    )
    user = gql["data"]["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    active_days = sum(1 for d in days if d["contributionCount"] > 0)

    # Last 12 calendar months bucketed by YYYY-MM
    today = datetime.datetime.now(IST).date()
    month_keys = []
    y, m = today.year, today.month
    for _ in range(12):
        month_keys.append((y, m))
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    month_keys.reverse()
    month_totals = collections.defaultdict(int)
    for d in days:
        month_totals[d["date"][:7]] += d["contributionCount"]
    monthly = [
        {
            "label": datetime.date(yy, mm, 1).strftime("%b"),
            "count": month_totals[f"{yy:04d}-{mm:02d}"],
        }
        for yy, mm in month_keys
    ]

    repos = user["repositories"]["nodes"]
    orig_repos = [r for r in repos if not r["isFork"] and r["name"] != USERNAME]
    lang_bytes: dict[str, int] = collections.defaultdict(int)
    total_stars = 0
    for r in orig_repos:
        total_stars += r["stargazerCount"]
        for edge in r["languages"]["edges"]:
            lang_bytes[edge["node"]["name"]] += edge["size"]
    total_b = sum(lang_bytes.values()) or 1
    languages = [
        {
            "name": name,
            "pct": round(size / total_b * 100.0, 1),
            "color": LANG_COLORS.get(name, "#8b7b6a"),
        }
        for name, size in sorted(lang_bytes.items(), key=lambda x: -x[1])[:6]
        if size / total_b * 100.0 >= 0.5
    ]

    prev = json.loads(STATS_PATH.read_text(encoding="utf-8")) if STATS_PATH.exists() else {}

    hourly = [0] * 24
    total_commits = 0
    lines_added = 0
    lines_deleted = 0
    total_files = 0
    stats_complete = True
    for r in orig_repos:
        page = 1
        while page <= 5:
            commits = api_request(
                f"https://api.github.com/repos/{USERNAME}/{r['name']}/commits?author={USERNAME}&per_page=100&page={page}",
                token,
            )
            if not commits:
                break
            for c in commits:
                ts = c["commit"]["author"]["date"]
                dt = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(IST)
                hourly[dt.hour] += 1
                total_commits += 1
            if len(commits) < 100:
                break
            page += 1

        # Count files in default branch tree
        try:
            tree = api_request(f"https://api.github.com/repos/{USERNAME}/{r['name']}/git/trees/HEAD?recursive=1", token)
            total_files += sum(1 for item in tree.get("tree", []) if item.get("type") == "blob")
        except Exception:
            stats_complete = False

        # Fetch real lines added/deleted (retry briefly if GitHub returns empty/202 cache miss)
        contrib = None
        for _ in range(4):
            resp = api_request(f"https://api.github.com/repos/{USERNAME}/{r['name']}/stats/contributors", token)
            if isinstance(resp, list) and resp:
                contrib = resp
                break
            time.sleep(2)
        if contrib:
            for entry in contrib:
                if (entry.get("author") or {}).get("login") == USERNAME:
                    lines_added += sum(w["a"] for w in entry.get("weeks", []))
                    lines_deleted += sum(w["d"] for w in entry.get("weeks", []))
        else:
            stats_complete = False

    if not stats_complete or lines_added == 0:
        lines_added = max(lines_added, prev.get("lines_added", 0))
        lines_deleted = max(lines_deleted, prev.get("lines_deleted", 0))
        total_files = max(total_files, prev.get("total_files", 0))

    night_owl = sum(hourly[h] for h in list(range(22, 24)) + list(range(0, 5)))
    night_pct = round(night_owl / total_commits * 100) if total_commits else 0

    stats = {
        "login": USERNAME,
        "name": user.get("name") or USERNAME,
        "location": user.get("location") or "Dehradun",
        "email": "singh.ayushmaan.2008@gmail.com",
        "updated_at": today.isoformat(),
        "total_contributions": cal["totalContributions"],
        "active_days": active_days,
        "total_commits": total_commits,
        "public_repos": len(repos),
        "original_repos": len(orig_repos),
        "total_stars": total_stars,
        "lines_added": lines_added,
        "lines_deleted": lines_deleted,
        "source_bytes": total_b,
        "total_files": total_files,
        "night_owl_commits": night_owl,
        "night_owl_pct": night_pct,
        "hourly_ist": hourly,
        "monthly": monthly,
        "languages": languages,
    }
    STATS_PATH.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    subprocess.check_call(["python3", str(Path(__file__).resolve().parent / "generate_assets.py"), "--theme", "avengers"])


if __name__ == "__main__":
    main()
