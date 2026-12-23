#!/usr/bin/env python3
"""Refresh the rotating engineering note and recent public GitHub activity."""

from datetime import datetime, timezone
import json
import os
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

USERNAME = "faatimamir"
README_PATH = "README.md"

ENGINEERING_NOTES = [
    "The answer should carry a path back to its evidence.",
    "Retrieval quality is part of answer quality.",
    "A model call is one step in a workflow, not the workflow.",
    "Measure where the system fails, not only how often it succeeds.",
    "When a tool fails, the next step should be deliberate.",
    "Good context changes the answer; irrelevant context only makes it longer.",
    "Production AI needs visible failure paths.",
]

NOTE_START = "<!-- ENGINEERING_NOTE:START -->"
NOTE_END = "<!-- ENGINEERING_NOTE:END -->"
ACTIVITY_START = "<!--START_SECTION:activity-->"
ACTIVITY_END = "<!--END_SECTION:activity-->"


def replace_section(document: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(document):
        raise ValueError(f"Missing README markers: {start} / {end}")
    return pattern.sub(
        lambda _: f"{start}\n{replacement}\n{end}",
        document,
        count=1,
    )


def fetch_public_events() -> list[dict]:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not available")

    request = Request(
        f"https://api.github.com/users/{USERNAME}/events/public?per_page=100",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "profile-readme-refresh",
        },
    )
    with urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, list):
        raise ValueError("GitHub events endpoint returned an unexpected response")
    return payload


def format_event(event: dict) -> str | None:
    event_type = event.get("type")
    payload = event.get("payload") or {}
    repo_name = (event.get("repo") or {}).get("name")
    if not repo_name:
        return None

    repo_url = f"https://github.com/{repo_name}"
    action = payload.get("action", "")

    if event_type == "PullRequestEvent":
        pull = payload.get("pull_request") or {}
        number = pull.get("number")
        url = pull.get("html_url")
        if not number or not url:
            return None
        if action == "closed" and pull.get("merged"):
            verb = "Merged"
        elif action == "closed":
            verb = "Closed"
        elif action == "opened":
            verb = "Opened"
        else:
            verb = "Updated"
        return f"{verb} pull request [#{number}]({url}) in [{repo_name}]({repo_url})"

    if event_type == "IssueCommentEvent":
        issue = payload.get("issue") or {}
        number = issue.get("number")
        url = issue.get("html_url")
        if not number or not url:
            return None
        return f"Commented on [#{number}]({url}) in [{repo_name}]({repo_url})"

    if event_type == "IssuesEvent":
        issue = payload.get("issue") or {}
        number = issue.get("number")
        url = issue.get("html_url")
        if not number or not url:
            return None
        verb = "Opened" if action == "opened" else "Closed" if action == "closed" else "Updated"
        return f"{verb} issue [#{number}]({url}) in [{repo_name}]({repo_url})"

    if event_type == "ReleaseEvent":
        release = payload.get("release") or {}
        tag = release.get("tag_name") or release.get("name") or "a release"
        url = release.get("html_url") or repo_url
        return f"Published [{tag}]({url}) in [{repo_name}]({repo_url})"

    if event_type == "PushEvent":
        commits = payload.get("commits") or []
        count = payload.get("size") or len(commits) or 1
        noun = "commit" if count == 1 else "commits"
        return f"Pushed {count} {noun} to [{repo_name}]({repo_url})"

    return None


def main() -> None:
    with open(README_PATH, "r", encoding="utf-8") as file:
        readme = file.read()

    today = datetime.now(timezone.utc).date()
    note = ENGINEERING_NOTES[today.toordinal() % len(ENGINEERING_NOTES)]
    readme = replace_section(readme, NOTE_START, NOTE_END, f"> “{note}”")

    try:
        events = fetch_public_events()
        activity_items = []
        seen = set()
        for event in events:
            line = format_event(event)
            if line and line not in seen:
                activity_items.append(line)
                seen.add(line)
            if len(activity_items) == 6:
                break

        activity = "\n".join(f"- {item}" for item in activity_items)
        if not activity:
            activity = "- No recent public activity to display yet."
        readme = replace_section(readme, ACTIVITY_START, ACTIVITY_END, activity)
    except (HTTPError, URLError, TimeoutError, ValueError, RuntimeError) as error:
        print(f"Could not refresh activity feed; keeping the previous entries: {error}")

    with open(README_PATH, "w", encoding="utf-8") as file:
        file.write(readme)


if __name__ == "__main__":
    main()
