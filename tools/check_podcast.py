#!/usr/bin/env python3
"""Check a podcast feed against what RSS 2.0, Apple Podcasts and PSP-1 ask for.

    tools/check_podcast.py FEED [SITE_DIR BASE_URL]

With the site's directory, the files that the feed names under BASE_URL have to be there, with the size and the
kind that it gives. The rules are those of
https://help.apple.com/itc/podcasts_connect/en.lproj/itcb54353390.html,
https://www.rssboard.org/rss-specification and
https://github.com/Podcast-Standards-Project/PSP-1-Podcast-RSS-Specification.
"""

import re
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ITUNES = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"
ATOM = "{http://www.w3.org/2005/Atom}"
PODCAST = "{https://podcastindex.org/namespace/1.0}"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}"
TYPES = {"mp3": "audio/mpeg", "m4a": "audio/x-m4a", "mp4": "video/mp4", "m4v": "video/x-m4v",
         "mov": "video/quicktime", "pdf": "application/pdf"}
DATE = re.compile(r"(Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d\d (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4} "
                  r"\d\d:\d\d:\d\d [+-]\d{4}")

faults = []


def expect(truth, what):
    if not truth:
        faults.append(what)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        self.found += [v or "" for k, v in attrs if k in ("href", "src")]


def whole(url, what):
    parts = urlsplit(url or "")
    expect(parts.scheme in ("http", "https") and parts.netloc, f"{what} is not a whole address: {url!r}")
    expect((url or "").isascii() and " " not in (url or ""), f"{what} has characters that are not encoded: {url!r}")


def file_of(url):
    """The file in the site that an address is of, or None for one elsewhere."""
    if len(sys.argv) < 4 or not url.startswith(sys.argv[3]):
        return None
    return Path(sys.argv[2]) / unquote(urlsplit(url[len(sys.argv[3]):]).path)


def one(parent, name, where):
    found = parent.findall(name)
    expect(len(found) == 1, f"{where} has {len(found)} of {name}")
    text = (found[0].text or "") if found else ""
    expect(text == text.strip(), f"{where}: {name} has space around it")
    return text


def date(text, where):
    expect(DATE.fullmatch(text), f"{where}: {text!r} is not a date of RFC 2822")
    if DATE.fullmatch(text):
        expect(parsedate_to_datetime(text).strftime("%a") == text[:3], f"{where}: the day of the week of {text!r} is wrong")


def main():
    root = ET.parse(sys.argv[1]).getroot()
    expect(root.tag == "rss" and root.get("version") == "2.0", "the feed is not RSS 2.0")
    channel = root.find("channel")

    for name in ("title", "link", "description", "language", ITUNES + "explicit", ITUNES + "author"):
        expect(one(channel, name, "the show"), f"the show has no {name}")

    whole(channel.findtext("link"), "the show's link")
    expect(len(channel.findtext("description", "").encode()) <= 4000, "the show's description is too long")
    expect(re.fullmatch(r"[A-Za-z]{2,3}(-[A-Za-z0-9]{1,8})*", channel.findtext("language", "")), "the language is not a code")
    expect(channel.findtext(ITUNES + "explicit") in ("true", "false"), "the show's explicit is neither true nor false")
    expect(channel.findtext(ITUNES + "type") in (None, "episodic", "serial"), "the show's type is not one")

    category = channel.find(ITUNES + "category")
    expect(category is not None and category.get("text"), "the show has no category")
    cover = channel.find(ITUNES + "image")
    expect(cover is not None, "the show has no cover")

    if cover is not None:
        whole(cover.get("href"), "the cover")
        there = file_of(cover.get("href"))
        expect(there is None or there.is_file(), "the cover is not in the site")

    self_link = [a for a in channel.findall(ATOM + "link") if a.get("rel") == "self"]
    expect(len(self_link) == 1, "the feed does not give its own address")
    for a in self_link:
        whole(a.get("href"), "the feed's own address")
        there = file_of(a.get("href"))
        expect(there is None or there.resolve() == Path(sys.argv[1]).resolve(), "the feed's own address is another's")

    items = channel.findall("item")
    expect(items, "there is no episode")
    guids, recordings = set(), set()

    for n, item in enumerate(items, 1):
        where = f"episode {n} ({item.findtext('title')})"

        expect(one(item, "title", where), f"{where} has no title")
        whole(item.findtext("link"), f"{where}: its link")
        date(one(item, "pubDate", where), where)

        guid = one(item, "guid", where)
        expect(guid and guid not in guids, f"{where}: its GUID is missing or another's")
        guids.add(guid)
        permalink = item.find("guid")
        expect(permalink is None or permalink.get("isPermaLink") == "false" or "://" in guid, f"{where}: its GUID is no address")

        enclosures = item.findall("enclosure")
        expect(len(enclosures) == 1, f"{where} has {len(enclosures)} recordings")
        for e in enclosures:
            url = e.get("url", "")
            whole(url, f"{where}: its recording")
            expect(url not in recordings, f"{where}: its recording is another's too")
            recordings.add(url)
            ext = urlsplit(url).path.rsplit(".", 1)[-1].lower()
            expect(TYPES.get(ext) == e.get("type"), f"{where}: the type {e.get('type')} is not that of .{ext}")
            expect(re.fullmatch(r"[1-9]\d*", e.get("length", "")), f"{where}: the length of its recording is not known")
            there = file_of(url)
            if there is not None:
                expect(there.is_file() and str(there.stat().st_size) == e.get("length"), f"{where}: the size of {there} is another")

        notes = item.findtext("description", "")
        expect(len(notes) <= 10000, f"{where}: its description is too long")
        for html in (notes, item.findtext(CONTENT + "encoded", "")):
            links = Links()
            links.feed(html)
            for link in links.found:
                expect(re.match(r"[a-z][a-z0-9+.-]*:", link), f"{where}: a link in its notes is not whole: {link!r}")

        for name in ("season", "episode", "duration"):
            text = item.findtext(ITUNES + name)
            expect(text is None or re.fullmatch(r"[1-9]\d*", text), f"{where}: its {name} is {text!r}")
        expect(item.findtext(ITUNES + "explicit") in (None, "true", "false"), f"{where}: explicit is neither true nor false")
        expect(item.findtext(ITUNES + "episodeType") in (None, "full", "trailer", "bonus"), f"{where}: its type is not one")
        for t in item.findall(PODCAST + "transcript"):
            whole(t.get("url"), f"{where}: its transcript")
            expect(t.get("type"), f"{where}: its transcript has no type")

    for f in faults:
        print(f"check_podcast: {sys.argv[1]}: {f}", file=sys.stderr)
    print(f"check_podcast: {len(items)} episodes, {len(faults)} faults")
    return 1 if faults else 0


sys.exit(main())
