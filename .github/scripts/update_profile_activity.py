#!/usr/bin/env python3
"""Refresh the daily engineering note, public activity, and project cards."""

from datetime import datetime, timezone
from html import escape
import json
import os
import re
import textwrap
from pathlib import Path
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

PROJECTS = [
    {
        "repo": "elasticsearch_visualizer",
        "title": "Elastic Lens",
        "category": "01 / SEARCH & RETRIEVAL",
        "summary": "A FastAPI browser tool for inspecting Elasticsearch indices, mappings and documents.",
        "language": "Python",
        "path": "profile/pin-elastic-lens.svg",
    },
    {
        "repo": "mcp-server-and-client",
        "title": "MCP server & client",
        "category": "02 / TOOL INTEGRATION",
        "summary": "A TypeScript MCP server and client built with the official SDK and Zod schemas.",
        "language": "TypeScript",
        "path": "profile/pin-mcp.svg",
    },
    {
        "repo": "RAG-implemenation-upload-pdf-doc-txt-files",
        "title": "Document RAG",
        "category": "03 / RETRIEVAL-AUGMENTED GENERATION",
        "summary": "A document question-answering workflow for uploaded PDFs, Word files and text.",
        "language": "Python",
        "path": "profile/pin-rag.svg",
    },
    {
        "repo": "ASL_detection",
        "title": "Sign language recognition",
        "category": "04 / COMPUTER VISION",
        "summary": "A computer-vision project for recognizing American Sign Language gestures.",
        "language": "Python",
        "path": "profile/pin-sign-language.svg",
    },
]

NOTE_START = "<!-- ENGINEERING_NOTE:START -->"
NOTE_END = "<!-- ENGINEERING_NOTE:END -->"
ACTIVITY_START = "<!--START_SECTION:activity-->"
ACTIVITY_END = "<!--END_SECTION:activity-->"


def github_get(url: str) -> dict | list:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not available")

    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "profile-readme-refresh",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def replace_section(document: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(document):
        raise ValueError(f"Missing README markers: {start} / {end}")
    return pattern.sub(
        lambda _: f"{start}\n{replacement}\n{end}",
        document,
        count=1,
    )


def wrap_svg_text(value: str, width: int = 66, max_lines: int = 2) -> list[str]:
    lines = textwrap.wrap(value, width=width, break_long_words=False, break_on_hyphens=False)
    return lines[:max_lines] or [""]


def generate_project_card(project: dict) -> None:
    api_url = f"https://api.github.com/repos/{USERNAME}/{project['repo']}"
    try:
        metadata = github_get(api_url)
        stars = int(metadata.get("stargazers_count") or 0)
        forks = int(metadata.get("forks_count") or 0)
        language = metadata.get("language") or project.get("language") or "Source"
    except (HTTPError, URLError, TimeoutError, ValueError, RuntimeError) as error:
        print(f"Could not fetch metadata for {project['repo']}: {error}")
        stars, forks, language = 0, 0, "Source"

    title = escape(project["title"])
    category = escape(project["category"])
    language = escape(str(language))
    summary_lines = wrap_svg_text(project["summary"])
    summary_svg = "\n".join(
        f'<text x="26" y="{91 + index * 19}" fill="#46545A" font-family="Arial, Helvetica, sans-serif" font-size="13">{escape(line)}</text>'
        for index, line in enumerate(summary_lines)
    )
    stats = escape(f"{language}   ·   ★ {stars}   ·   forks {forks}")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="166" viewBox="0 0 480 166" role="img" aria-label="{title} repository card">
  <rect width="480" height="166" rx="13" fill="#F5F5F0" stroke="#D9DED8" stroke-width="1.2"/>
  <path d="M13 1H13V165" stroke="#55776F" stroke-width="5" stroke-linecap="round"/>
  <text x="26" y="29" fill="#55776F" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="10" letter-spacing="1.3">{category}</text>
  <text x="26" y="63" fill="#202A2E" font-family="Georgia, 'Times New Roman', serif" font-size="22" font-weight="700">{title}</text>
  {summary_svg}
  <path d="M26 128H454" stroke="#D9DED8" stroke-width="1"/>
  <text x="26" y="149" fill="#68756F" font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="11">{stats}</text>
</svg>
"""
    output = Path(project["path"])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(svg, encoding="utf-8")


def generate_project_cards() -> None:
    for project in PROJECTS:
        generate_project_card(project)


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


def refresh_activity(readme: str) -> str:
    try:
        events = github_get(
            f"https://api.github.com/users/{USERNAME}/events/public?per_page=100"
        )
        if not isinstance(events, list):
            raise ValueError("GitHub events endpoint returned an unexpected response")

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
        return replace_section(readme, ACTIVITY_START, ACTIVITY_END, activity)
    except (HTTPError, URLError, TimeoutError, ValueError, RuntimeError) as error:
        print(f"Could not refresh activity feed; keeping the previous entries: {error}")
        return readme


def main() -> None:
    readme_path = Path(README_PATH)
    readme = readme_path.read_text(encoding="utf-8")

    today = datetime.now(timezone.utc).date()
    note = ENGINEERING_NOTES[today.toordinal() % len(ENGINEERING_NOTES)]
    readme = replace_section(readme, NOTE_START, NOTE_END, f"> “{note}”")
    readme = refresh_activity(readme)
    readme_path.write_text(readme, encoding="utf-8")

    generate_project_cards()


if __name__ == "__main__":
    main()
