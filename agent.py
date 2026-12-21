
import re
import socket
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

# =====================================
# M.A FILM FUSE - AI VIDEO AGENT
# =====================================

CHANNEL_NAME = "M.A Film Fuse"
VIDEO_LANGUAGE = "Simple Hindi-Urdu"

VIDEOS_PER_WEEK = 1
VIDEO_LENGTH_MINUTES = 15
MAX_STORIES_PER_SEARCH = 8
REQUEST_TIMEOUT_SECONDS = 20

OUTPUT_DIR = Path("output")
OUTPUT_FILE = OUTPUT_DIR / "weekly_movie_research.md"

CONTENT_TOPICS = [
    "Upcoming Hollywood Movies",
    "Upcoming Bollywood Movies",
    "Top 10 Action Movies",
    "Top 10 Adventure Movies",
    "Upcoming Blockbusters",
]

SEARCHES = [
    "upcoming Hollywood movies release dates",
    "upcoming Bollywood movies release dates",
    "upcoming action adventure blockbuster movies",
    "latest Hollywood movie announcements",
    "latest Bollywood movie announcements",
]


def clean_text(value):
    """Clean text received from RSS."""
    if not value:
        return ""
    return re.sub(r"\s+", " ", value).strip()


def get_news(query):
    """Get movie news from Google News RSS."""

    params = urllib.parse.urlencode({
        "q": query,
        "hl": "en-US",
        "gl": "US",
        "ceid": "US:en",
    })

    url = "https://news.google.com/rss/search?" + params

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; MAFilmFuse/1.0)"
        }
    )

    try:
        with urllib.request.urlopen(
            request, timeout=REQUEST_TIMEOUT_SECONDS
        ) as response:
            xml_data = response.read()

        root = ET.fromstring(xml_data)
        results = []

        for item in root.findall("./channel/item")[:MAX_STORIES_PER_SEARCH]:
            title = clean_text(item.findtext("title"))
            link = clean_text(item.findtext("link"))
            published = clean_text(item.findtext("pubDate"))

            if title:
                results.append({
                    "title": title,
                    "link": link,
                    "date": published,
                })

        return results

    except (
        urllib.error.URLError,
        urllib.error.HTTPError,
        socket.timeout,
        TimeoutError,
        ET.ParseError,
        OSError,
        ValueError,
    ) as error:
        print(f"Research error for '{query}': {error}")
        return []


def create_report():
    """Research movie news and save a Markdown report."""

    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        print(f"Could not create output folder: {error}")
        return False

    today = datetime.now(timezone.utc).strftime(
        "%Y-%m-%d %H:%M UTC"
    )

    all_results = []

    print("\nM.A FILM FUSE: MOVIE RESEARCH STARTED\n")

    for query in SEARCHES:
        print(f"Searching: {query}")

        for story in get_news(query):
            all_results.append((query, story))

    report = [
        f"# {CHANNEL_NAME} - Weekly Movie Research",
        "",
        f"Research date: {today}",
        f"Video language: {VIDEO_LANGUAGE}",
        f"Planned long videos per week: {VIDEOS_PER_WEEK}",
        f"Target video length: {VIDEO_LENGTH_MINUTES} minutes",
        "",
        "## Content Topics",
        "",
    ]

    report.extend(f"- {topic}" for topic in CONTENT_TOPICS)

    report.extend([
        "",
        "## Movie News and Research",
        "",
    ])

    seen_titles = set()
    unique_count = 0

    for query, story in all_results:
        title = story["title"]
        title_key = title.casefold()

        if title_key in seen_titles:
            continue

        seen_titles.add(title_key)
        unique_count += 1

        report.extend([
            f"### {title}",
            f"Search topic: {query}",
            f"Published: {story['date'] or 'Date unavailable'}",
            f"Source: {story['link'] or 'Link unavailable'}",
            "",
        ])

    if unique_count == 0:
        report.append(
            "No stories were retrieved. Check the internet connection "
            "and try running the research again."
        )

    report.extend([
        "",
        "## Video Production Plan",
        "",
        "1. Select the most useful movie stories.",
        "2. Verify movie names, release dates, and details.",
        "3. Write an original script in simple Hindi-Urdu.",
        "4. Prepare narration and original or properly licensed visuals.",
        "5. Edit the planned 15-minute video.",
        "6. Create a thumbnail, title, and description.",
        "7. Check factual accuracy and copyright permissions.",
        "8. Review the finished video before uploading to YouTube.",
        "",
        "## Important Notes",
        "",
        "- News headlines are research leads, not verified facts.",
        "- Confirm important details with reliable sources.",
        "- Do not use copyrighted footage or music without permission.",
        "- This version only creates a movie research report.",
        "- It does not write a complete script, generate voice, edit video,",
        "  create a thumbnail, or upload to YouTube.",
        "",
    ])

    try:
        OUTPUT_FILE.write_text(
            "\n".join(report),
            encoding="utf-8"
        )
    except OSError as error:
        print(f"Could not save the research report: {error}")
        return False

    print("\nResearch completed.")
    print(f"Unique stories found: {unique_count}")
    print(f"Report saved to: {OUTPUT_FILE}")

    return True


def start_agent():
    """Start the M.A Film Fuse research agent."""

    print("================================")
    print(CHANNEL_NAME)
    print("AI VIDEO AGENT")
    print("================================")
    print(f"Language: {VIDEO_LANGUAGE}")
    print(f"Long videos per week: {VIDEOS_PER_WEEK}")
    print(f"Target length: {VIDEO_LENGTH_MINUTES} minutes")

    return create_report()


if __name__ == "__main__":
    start_agent()
