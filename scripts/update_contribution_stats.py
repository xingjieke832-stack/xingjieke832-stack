"""Render a profile contribution card from GitHub's public GraphQL data."""

import argparse
import datetime as dt
import html
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen


QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    repositories(privacy: PUBLIC, ownerAffiliations: [OWNER]) { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalIssueContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount } }
      }
    }
  }
}
"""


def query_profile(login, token):
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-contribution-card",
        },
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise RuntimeError("GitHub GraphQL did not return the requested profile")
    return payload["data"]["user"]


def color_for(count, maximum):
    colors = ("#24374b", "#14665f", "#179b87", "#40dac0", "#a1f9e9")
    if not count:
        return colors[0]
    level = min(4, max(1, (count * 4 + maximum - 1) // maximum))
    return colors[level]


def render(user):
    contribution = user["contributionsCollection"]
    calendar = contribution["contributionCalendar"]
    weeks = calendar["weeks"]
    days = [day for week in weeks for day in week["contributionDays"]]
    if not days:
        raise ValueError("GitHub returned an empty contribution calendar")
    maximum = max(1, max(day["contributionCount"] for day in days))
    active_days = sum(day["contributionCount"] > 0 for day in days)
    recorded_days = sorted(day["date"] for day in days)
    metrics = [
        ("Contributions", calendar["totalContributions"], "#60e7d1"),
        ("Commits", contribution["totalCommitContributions"], "#89cfff"),
        ("Issues", contribution["totalIssueContributions"], "#f8ce83"),
        ("Pull requests", contribution["totalPullRequestContributions"], "#c8b7ff"),
        ("Public repos", user["repositories"]["totalCount"], "#8fe0a0"),
    ]
    esc = html.escape
    pieces = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 338" width="960" height="338" role="img" aria-labelledby="title description">',
        f'<title id="title">{esc(user["login"])} GitHub contribution statistics</title>',
        f'<desc id="description">GitHub calendar from {recorded_days[0]} to {recorded_days[-1]}. {calendar["totalContributions"]} contributions; {active_days} active days.</desc>',
        '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0a182b"/><stop offset="1" stop-color="#123e49"/></linearGradient></defs>',
        '<rect x="1" y="1" width="958" height="336" rx="17" fill="url(#bg)" stroke="#365972"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
        '<g fill="none" stroke="#5de3ce" stroke-width="2.5" stroke-linecap="round"><circle cx="38" cy="35" r="7"/><path d="M45 35h15l7-9 11 17 6-8h12"/></g>',
        '<text x="110" y="43" font-size="24" fill="#f1fbff" font-weight="700">GitHub Contributions</text>',
        f'<text x="924" y="42" font-size="14" fill="#a6ccd7" text-anchor="end">{esc(user["login"])} · last 12 months</text>',
    ]
    for index, (label, number, color) in enumerate(metrics):
        x = 32 + index * 180
        pieces.extend([
            f'<rect x="{x}" y="63" width="176" height="81" rx="10" fill="#182d42" stroke="#375769"/>',
            f'<rect x="{x + 11}" y="76" width="4" height="54" rx="2" fill="{color}"/>',
            f'<text x="{x + 24}" y="94" font-size="14" fill="#bcdae4">{label}</text>',
            f'<text x="{x + 24}" y="129" font-size="30" font-weight="700" fill="{color}">{number:,}</text>',
        ])

    step = min(16.1, 849 / max(1, len(weeks)))
    cell = step - 3
    previous_month = None
    last_label_week = -3
    for wi, week in enumerate(weeks):
        first = dt.date.fromisoformat(week["contributionDays"][0]["date"])
        month = first.strftime("%b")
        if month != previous_month:
            previous_month = month
            if (wi > 0 or first.day <= 21) and wi - last_label_week >= 3:
                pieces.append(f'<text x="{57 + wi * step:.1f}" y="169" font-size="12" fill="#a6ccd7">{month}</text>')
                last_label_week = wi
        for day in week["contributionDays"]:
            x = 57 + wi * step
            y = 179 + day["weekday"] * 16
            color = color_for(day["contributionCount"], maximum)
            pieces.append(f'<rect x="{x:.1f}" y="{y}" width="{cell:.1f}" height="13" rx="2" fill="{color}"><title>{day["date"]}: {day["contributionCount"]} contributions</title></rect>')

    for weekday, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        pieces.append(f'<text x="49" y="{189 + weekday * 16}" font-size="11" fill="#a6ccd7" text-anchor="end">{name}</text>')
    pieces.append(f'<text x="32" y="317" font-size="13" fill="#b5d7df">{recorded_days[0]} — {recorded_days[-1]} · {active_days} active days</text>')
    pieces.append('<text x="764" y="317" font-size="11" fill="#a6ccd7">Less</text>')
    for index, color in enumerate(("#24374b", "#14665f", "#179b87", "#40dac0", "#a1f9e9")):
        pieces.append(f'<rect x="{795 + index * 17}" y="306" width="13" height="13" rx="2" fill="{color}"/>')
    pieces.append('<text x="884" y="317" font-size="11" fill="#a6ccd7">More</text></g></svg>')
    return "\n".join(pieces) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--login", default=os.environ.get("GITHUB_REPOSITORY_OWNER", "xingjieke832-stack"))
    parser.add_argument("--output", type=Path, default=Path("assets/contribution-stats.svg"))
    args = parser.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        parser.error("GITHUB_TOKEN is required")
    profile = query_profile(args.login, token)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render(profile), encoding="utf-8")
    print("Updated from GitHub contributionsCollection:", profile["contributionsCollection"]["contributionCalendar"]["totalContributions"], "contributions")


if __name__ == "__main__":
    main()
