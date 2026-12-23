#!/usr/bin/env python3
"""Compare a site as the Scala juicer builds it with the same site as this juicer builds it.

    tools/compare.py SITE [--old-site DIR] [--shots PAGE,PAGE...]

SITE is a directory with a site in it, and `--old-site` the same site as the Scala juicer is to build it,
where that differs: another copy of it, with the themes as they were. Neither is written to. Each is copied
into the work directory, with its themes, and built there.

    tools/compare.py docs/demos/juicerwiki --old-site ~/dev/juicer/docs/demos/juicerwiki --shots /,/tags/

What it reports, in this order:

  files    paths that only one of the two has. A fingerprint in a name is left out of it.
  html     every page that both have, read as HTML and compared tag by tag, attribute by attribute (link
           destinations included) and word by word. Ignored are only the order of attributes, `<br />`
           against `<br>`, how a character is escaped, whitespace beside a block tag, and which whitespace
           separates two words; inside `<pre>` every character counts but the line's end that closes it, which
           a browser does not show. Places that differ in the same way
           are counted together, most frequent first, with one page as the example.
  data     sitemap, robots, search index and feeds, compared as data, without the time of the build,
           without the spaces in the text of the search index, and without the HTML of a feed's entries, which
           is that of the pages; it is only seen to be there.
  links    every link, image, script and style sheet in the NEW tree that leads to nothing in it, and every
           anchor that is not on the page it names.
  shots    the pages given with `--shots`, in Chrome, light and dark, 1280 and 390 pixels wide, and as
           printed: which differ, in how many pixels, and in what part of the page. The images are in
           `shots/` of the work directory: `<page>.<view>.old.png`, `.new.png` and, if they differ, `.diff.png`.

Other options:

  --new PROGRAM     this juicer (default: ./juicer beside `tools/`)
  --old PROGRAM     the Scala juicer, which may be several words (default: juicer)
  --old-assets      the old program can run sass and esbuild. The released binary cannot, and would publish
                    a style sheet's source, so its `[assets]` is turned off unless this is given
  --base URL        the base URL of both (default: http://compare.test/sub/, so a link that forgets the
                    base path is seen)
  --set TOML        a line of configuration for both sites, such as 'slugStyle = "github"'; may be repeated
  --set-old TOML    the same for the old one alone
  --work DIR        where to build (default: a new temporary directory, which is kept and named)
  --limit N         how many kinds of difference to print for each part (default 40)
  --only PARTS      some of the parts, such as `html,links`; the sites are always built

It needs Python 3.11, and for the screenshots Google Chrome and ImageMagick's `magick`.
It exits with 1 if anything differs or a link is broken.
"""

import argparse, collections, concurrent.futures, fcntl, html.parser, http.server
import json, os, pathlib, re, shlex, shutil, subprocess, sys, tempfile, threading, tomllib, base64
import urllib.parse
import xml.etree.ElementTree as ET

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FINGERPRINT = re.compile(r"[.-][0-9a-f]{8,64}(\.(?:css|js|mjs|map|[a-z0-9]{2,5}))$")

BLOCKS = set("""address article aside blockquote body br button dd details dialog div dl dt fieldset figcaption
figure footer form h1 h2 h3 h4 h5 h6 head header hr html li link main meta nav ol option p picture pre
script section source style summary table tbody td template tfoot th thead title tr ul video audio svg path
!doctype""".split())

VIEWS = {
    "desktop-light": (1280, 900, "light", ""), "desktop-dark": (1280, 900, "dark", ""),
    "phone-light": (390, 844, "light", ""), "phone-dark": (390, 844, "dark", ""),
    "print": (800, 1100, "light", "print"),
}


# ---- building

def site_settings(site):
    """The keys of every configuration file of a site, the last one winning, as juicer reads them."""
    found = {}
    for f in sorted(site.glob("*.toml")):
        found.update(tomllib.loads(f.read_text()))
    return found


def build(which, program, site, work, base, extra):
    site = site.resolve()
    conf = site_settings(site)
    copy, out = work / f"{which}-site", work / which
    skip = {conf.get("publicDir", "public"), ".git", *conf.get("excludeDirs", [])}
    for old in (copy, out):
        if old.exists():
            shutil.rmtree(old)
    shutil.copytree(site, copy, ignore=lambda d, names: skip & set(names) if pathlib.Path(d) == site else [])
    themes = (site / conf.get("themeDir", "themes")).resolve()
    # The Scala juicer finds no themes outside the site by an absolute path, so they are copied into it.
    if themes.is_dir() and not themes.is_relative_to(site):
        shutil.copytree(themes, copy / "themes")
        extra = ['themeDir = "themes"', *extra]
    # Read last, and a file of its own, as a key added to `site.toml` would fall into that file's last table.
    (copy / "zz-compare.toml").write_text("\n".join(extra) + "\n")
    done = subprocess.run([*program, "build", "-s", str(copy), "-d", str(out), "-b", base],
                          capture_output=True, text=True)
    said = (done.stdout + done.stderr).replace(str(copy), "SITE").strip()
    if done.returncode != 0 or not out.is_dir():
        sys.exit(f"the {which} build failed ({done.returncode}):\n{said[-3000:]}")
    return out, said


def tree(root):
    """The published files by their names without fingerprints."""
    found = {}
    for f in root.rglob("*"):
        rel = f.relative_to(root).as_posix()
        if f.is_file() and rel != ".juicer-files":
            found[plain(rel)] = f
    return found


def plain(name):
    return FINGERPRINT.sub(r"\1", name)


# ---- HTML

class Tokens(html.parser.HTMLParser):
    """A page as a list of tokens: `<tag a="1">`, `</tag>`, and words, or the whole text inside `<pre>`."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.all, self.pre, self.text = [], 0, ""
        self.feed(text)
        self.close()
        self.words()

    def words(self, beside_block=True, ends_code=False):
        text, self.text = self.text, ""
        if not text:
            return
        if self.pre:
            if text != "\n" or not ends_code:
                self.all.append(text.removesuffix("\n") if ends_code else text)
            return
        # A space is a token of its own between inline things, where it is seen.
        parts = text.split()
        if text[0].isspace() and self.all and not self.after_block():
            self.all.append(" ")
        self.all.extend(parts)
        if parts and text[-1].isspace() and not beside_block:
            self.all.append(" ")

    def after_block(self):
        last = self.all[-1]
        m = re.match(r"</?([^\s>]+)", last)
        return last == " " or bool(m and m[1].lower() in BLOCKS)

    def tag(self, name, shown):
        self.words(beside_block=name in BLOCKS, ends_code=self.pre and shown in ("</code>", "</pre>"))
        if name in BLOCKS and self.all and self.all[-1] == " ":
            self.all.pop()
        self.all.append(shown)

    def handle_starttag(self, tag, attrs):
        shown = "".join(f' {k}="{plain_link(k, v or "")}"' for k, v in sorted(attrs))
        self.tag(tag, f"<{tag}{shown}>")
        self.pre += tag == "pre"

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in ("br", "hr", "img", "input", "link", "meta", "source"):
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        self.tag(tag, f"</{tag}>")
        self.pre -= tag == "pre" and self.pre > 0

    def handle_data(self, data):
        self.text += data

    def handle_decl(self, decl):
        self.tag("!doctype", f"<!{decl.lower()}>")


def plain_link(key, value):
    if key == "class":
        return " ".join(value.split())
    return plain(value) if key in ("href", "src") else value


def page_differences(files):
    """Where two pages differ: what the old has, what the new has, and what comes before it."""
    raw = [f.read_text(errors="replace") for f in files]
    if raw[0] == raw[1]:
        return []
    a, b = (Tokens(t).all for t in raw)
    return [(clip(a[i:j]), clip(b[k:l]), " ".join(a[max(0, i - 3):i])[-70:]) for i, j, k, l in changes(a, b)]


def changes(a, b):
    """Where two lists differ, `a[i:j]` against `b[k:l]`, by `diff`: difflib takes minutes over a long page."""
    with tempfile.TemporaryDirectory() as d:
        files = [pathlib.Path(d, n) for n in "ab"]
        for f, tokens in zip(files, (a, b)):
            f.write_text("".join(json.dumps(t) + "\n" for t in tokens))
        said = subprocess.run(["diff", *map(str, files)], capture_output=True, text=True).stdout
    for i, j, op, k, l in re.findall(r"^(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$", said, re.M):
        i, k, j, l = int(i), int(k), int(j or i), int(l or k)
        yield (i if op == "a" else i - 1), j, (k if op == "d" else k - 1), l


def compare_html(old, new, limit):
    kinds = collections.defaultdict(list)
    names = [rel for rel in sorted(set(old) & set(new)) if rel.endswith(".html")]
    with concurrent.futures.ProcessPoolExecutor(6) as pool:
        each = list(pool.map(page_differences, [(old[n], new[n]) for n in names]))
    for rel, places in zip(names, each):
        for was, now, near in places:
            kinds[(was, now)].append((rel, near))
    compared, pages = len(names), sum(map(bool, each))
    places = sum(map(len, kinds.values()))
    print(f"\n== html: {compared} pages compared, {pages} differ, in {places} places of {len(kinds)} kinds")
    for (was, now), where in sorted(kinds.items(), key=lambda x: -len(x[1]))[:limit]:
        print(f"  {len(where)}x in {len({r for r, _ in where})} pages, as {where[0][0]} after {where[0][1]!r}")
        print(f"      old: {was}\n      new: {now}")
    return places


def clip(tokens):
    text = " ".join(tokens).replace("\n", "\\n")
    return text if len(text) < 400 else text[:260] + " […] " + text[-120:]


# ---- generated files

def compare_files(old, new, limit):
    count = 0
    print(f"\n== files: {len(old)} old, {len(new)} new")
    for title, names in (("only the old has", set(old) - set(new)), ("only the new has", set(new) - set(old))):
        count += len(names)
        for name in sorted(names)[:limit]:
            print(f"  {title} {name}")
        if len(names) > limit:
            print(f"  ... and {len(names) - limit} more that {title}")
    return count


def flat(e):
    return (e.tag.split("}")[-1], tuple(sorted(e.attrib.items())), " ".join((e.text or "").split()),
            tuple(flat(c) for c in e))


def as_data(name, text):
    """A generated file as `{what: value}`, or None if it is not one of those compared."""
    if name == "robots.txt":
        return {f"line {i}": s for i, s in enumerate(text.split("\n"), 1) if s.strip()}
    if name == "search.json":
        entries = json.loads(text)
        return {f"{e['url']} {k}": "".join(v.split()) if isinstance(v, str) else v for e in entries for k, v in e.items()}
    if name == "sitemap.xml":
        return {f"{x[2]} {part[0]} {dict(part[1]).get('hreflang', '')}": part[2] or part[1]
                for u in map(flat, ET.fromstring(text)) for x in u[3] if x[0] == "loc" for part in u[3]}
    if name.endswith("feed.xml"):
        found, built = {}, max(re.findall(r"<updated>([^<]*)", text), default="")
        for i, e in enumerate(map(flat, ET.fromstring(text))):
            if e[0] == "entry":
                key = next((c[2] for c in e[3] if c[0] == "id"), i)
                for c in e[3]:
                    if c[0] == "content" or (c[0] == "updated" and c[2][:16] == built[:16]):
                        c = (c[0], (), "there", ())
                    found[f"{key} {c[0]} {dict(c[1]).get('rel', '')}"] = c[1:]
            elif e[0] != "updated":
                found[f"feed {e[0]} {dict(e[1]).get('rel', '')}"] = e[1:]
        return found
    return None


def compare_data(old, new, limit):
    count, shown = 0, []
    for rel in sorted(set(old) & set(new)):
        if rel.split("/")[-1] not in ("robots.txt", "search.json", "sitemap.xml", "feed.xml"):
            continue
        a, b = (as_data(rel, f.read_text()) for f in (old[rel], new[rel]))
        keys = [k for k in [*a, *(k for k in b if k not in a)] if a.get(k) != b.get(k)]
        count += len(keys)
        shown.append(f"  {rel}: {len(a)} values, {len(keys)} differ")
        for k in keys[:max(4, limit // 6)]:
            was, now = str(a.get(k, "(none)")), str(b.get(k, "(none)"))
            at = next((i for i, (x, y) in enumerate(zip(was, now)) if x != y), min(len(was), len(now)))
            shown.append(f"      {k}\n        old: {was[max(0, at - 40):at + 120]}\n        new: {now[max(0, at - 40):at + 120]}")
    print(f"\n== data: {count} values differ")
    print("\n".join(shown))
    return count


# ---- links

class Links(html.parser.HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.to = set(), []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        at = dict(attrs)
        self.ids.update(v for k, v in attrs if v and (k == "id" or (k == "name" and tag == "a")))
        for k in ("href", "src", "poster"):
            if at.get(k):
                self.to.append(at[k])
        for one in (at.get("srcset") or "").split(","):
            if one.strip():
                self.to.append(one.split()[0])


def check_links(root, base, limit):
    host, sub = base.split("://")[1].split("/", 1)
    pages = {f: Links(f.read_text(errors="replace")) for f in root.rglob("*.html")}
    broken = collections.defaultdict(list)
    checked = 0
    for f, page in pages.items():
        here = base + f.relative_to(root).as_posix().removesuffix("index.html")
        for href in page.to:
            url = urllib.parse.urlsplit(urllib.parse.urljoin(here, href))
            if url.scheme not in ("http", "https") or url.netloc != host:
                continue
            checked += 1
            where = urllib.parse.unquote(url.path)
            if not (where + "/").startswith("/" + sub):
                broken[f"{href} is outside the base path"].append(here)
                continue
            target = root / where[len(sub) + 1:]
            if target.is_dir():
                target = target / "index.html"
            anchor = urllib.parse.unquote(url.fragment)
            if not target.is_file():
                broken[f"{href} leads to nothing"].append(here)
            elif anchor and target in pages and anchor not in pages[target].ids:
                broken[f"{href} has no such anchor"].append(here)
    print(f"\n== links: {checked} in the new tree checked, {sum(map(len, broken.values()))} broken")
    for what, where in sorted(broken.items(), key=lambda x: -len(x[1]))[:limit]:
        print(f"  {what}, on {len(where)}: {where[0].removeprefix(base[:-1])}")
    return len(broken)


# ---- screenshots

class Chrome:
    """A headless Chrome, spoken to over a pair of pipes, so that nothing need be installed for it."""

    def __init__(self, profile):
        mine_r, its_w = os.pipe()
        its_r, mine_w = os.pipe()
        high = [fcntl.fcntl(fd, fcntl.F_DUPFD, 100) for fd in (its_r, its_w)]
        for fd in (its_r, its_w):
            os.close(fd)

        def place():
            os.dup2(high[0], 3)
            os.dup2(high[1], 4)

        self.process = subprocess.Popen(
            [CHROME, "--headless=new", "--remote-debugging-pipe", "--no-first-run", "--disable-extensions",
             "--hide-scrollbars", "--font-render-hinting=none", "--disable-lcd-text",
             "--force-color-profile=srgb", "--host-resolver-rules=MAP compare.test 127.0.0.1",
             f"--user-data-dir={profile}", "about:blank"],
            preexec_fn=place, pass_fds=(3, 4), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for fd in high:
            os.close(fd)
        self.out, self.into = os.fdopen(mine_w, "wb", buffering=0), os.fdopen(mine_r, "rb")
        self.next, self.rest, self.session = 0, b"", None
        target = self.call("Target.createTarget", url="about:blank")["targetId"]
        self.session = self.call("Target.attachToTarget", targetId=target, flatten=True)["sessionId"]
        self.call("Page.enable")

    def read(self):
        while b"\0" not in self.rest:
            more = self.into.read1(1 << 20)
            if not more:
                raise RuntimeError("Chrome ended")
            self.rest += more
        one, self.rest = self.rest.split(b"\0", 1)
        return json.loads(one)

    def call(self, method, **params):
        self.next += 1
        message = {"id": self.next, "method": method, "params": params}
        if self.session:
            message["sessionId"] = self.session
        self.out.write(json.dumps(message).encode() + b"\0")
        while True:
            got = self.read()
            if got.get("id") == self.next:
                if "error" in got:
                    raise RuntimeError(f"{method}: {got['error']}")
                return got["result"]
            if got.get("method") == "Page.loadEventFired":
                self.loaded = True

    def shoot(self, url, view, file):
        width, height, scheme, media = VIEWS[view]
        self.call("Emulation.setDeviceMetricsOverride", width=width, height=height, deviceScaleFactor=1,
                  mobile=width < 500)
        self.call("Emulation.setEmulatedMedia", media=media, features=[
            {"name": "prefers-color-scheme", "value": scheme}, {"name": "prefers-reduced-motion", "value": "reduce"}])
        self.loaded = False
        self.call("Page.navigate", url=url)
        while not self.loaded:
            self.loaded = self.read().get("method") == "Page.loadEventFired" or self.loaded
        self.call("Runtime.evaluate", awaitPromise=True, expression="""(async () => {
            const s = document.createElement('style')
            s.textContent = '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}'
            document.head.append(s)
            document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager')
            await document.fonts.ready
            await Promise.all([...document.images].map(i => i.decode().catch(() => 0)))
            await new Promise(r => setTimeout(r, 150))
        })()""")
        size = self.call("Page.getLayoutMetrics")["cssContentSize"]
        shot = self.call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                         clip={"x": 0, "y": 0, "width": width, "height": min(size["height"], 16000), "scale": 1})
        file.write_bytes(base64.b64decode(shot["data"]))

    def close(self):
        self.process.terminate()
        self.process.wait()


def serve(root, prefix):
    class Handler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            asked = urllib.parse.unquote(urllib.parse.urlsplit(path).path)
            return str(root / asked.removeprefix(prefix).lstrip("/"))

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]


def magick(*args):
    done = subprocess.run(["magick", *map(str, args)], capture_output=True, text=True)
    return (done.stdout + done.stderr).strip()


def compare_shots(roots, base, pages, work):
    folder = work / "shots"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir()
    prefix = "/" + base.split("://")[1].split("/", 1)[1]
    ports = {which: serve(root, prefix) for which, root in roots.items()}
    jobs = [(p, v) for p in pages for v in VIEWS]
    name = lambda page, view, which: folder / f"{page.strip('/').replace('/', '_') or 'home'}.{view}.{which}.png"

    def shoot(some):
        def work_through(n):
            if not some[n::4]:
                return
            chrome = Chrome(work / f"chrome-{n}")
            try:
                # Both of a pair in one Chrome, as two of them may draw the same letters a shade apart.
                for page, view in some[n::4]:
                    for which in roots:
                        url = f"http://compare.test:{ports[which]}{prefix.rstrip('/')}{page}"
                        chrome.shoot(url, view, name(page, view, which))
            finally:
                chrome.close()
                shutil.rmtree(work / f"chrome-{n}", ignore_errors=True)

        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            list(pool.map(work_through, range(4)))

    def difference(at):
        page, view = at
        old, new, diff = (name(page, view, w) for w in ("old", "new", "diff"))
        sizes = [magick("identify", "-format", "%w %h", f).split() for f in (old, new)]
        height = max(int(s[1]) for s in sizes)
        fit = ["-background", "magenta", "-extent", f"{sizes[0][0]}x{height}"]
        # A channel may be off by two in 255, which nobody can see.
        found = magick("(", old, *fit, ")", "(", new, *fit, ")", "-compose", "difference", "-composite",
                       "-channel", "RGB", "-separate", "-evaluate-sequence", "max", "-threshold", "0.8%",
                       "-write", diff, "-format", "%[fx:round(mean*w*h)] %@", "info:")
        pixels, _, box = found.partition(" ")
        if pixels == "0":
            diff.unlink()
            return None
        taller = "" if sizes[0] == sizes[1] else f", {sizes[0][1]} pixels high against {sizes[1][1]}"
        return f"{pixels} pixels ({100 * float(pixels) / (int(sizes[0][0]) * height):.2f}%) in {box}{taller}"

    found = dict.fromkeys(jobs)
    # Chrome now and then draws a page a little differently from itself, so what differs is taken again.
    for again in range(3):
        some = [at for at in jobs if again == 0 or found[at]]
        shoot(some)
        with concurrent.futures.ThreadPoolExecutor(6) as pool:
            found.update(zip(some, pool.map(difference, some)))
        if all(re.search(r"high|\d{4,} pixels", f or "high") for f in found.values()):
            break
    differ = sum(map(bool, found.values()))
    print(f"\n== shots: {len(jobs)} compared, {differ} differ; in {folder}")
    print("\n".join(f"  {p} {v}: {f or 'the same'}" for (p, v), f in found.items()))
    return differ


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("site", type=pathlib.Path)
    ask.add_argument("--old-site", type=pathlib.Path)
    ask.add_argument("--new", default=str(pathlib.Path(__file__).resolve().parent.parent / "juicer"))
    ask.add_argument("--old", default="juicer")
    ask.add_argument("--old-assets", action="store_true")
    ask.add_argument("--base", default="http://compare.test/sub/")
    ask.add_argument("--set", action="append", default=[])
    ask.add_argument("--set-old", action="append", default=[])
    ask.add_argument("--shots", default="")
    ask.add_argument("--work", type=pathlib.Path)
    ask.add_argument("--limit", type=int, default=40)
    ask.add_argument("--only", default="files,html,data,links,shots")
    args = ask.parse_args()
    base = args.base.rstrip("/") + "/"
    work = (args.work or pathlib.Path(tempfile.mkdtemp(prefix="juicer-compare-"))).resolve()
    work.mkdir(parents=True, exist_ok=True)
    print(f"working in {work}")
    no_assets = [] if args.old_assets else ["[assets]", "enabled = false"]
    old, _ = build("old", shlex.split(args.old), args.old_site or args.site, work, base,
                   [*args.set, *args.set_old, *no_assets])
    new, said = build("new", [args.new], args.site, work, base, args.set)
    if said:
        print(f"\n== the new build says:\n{said}")
    parts, a, b, count = args.only.split(","), tree(old), tree(new), 0
    if "files" in parts:
        count += compare_files(a, b, args.limit)
    if "html" in parts:
        count += compare_html(a, b, args.limit)
    if "data" in parts:
        count += compare_data(a, b, args.limit)
    if "links" in parts:
        count += check_links(new, base, args.limit)
    if "shots" in parts and args.shots:
        count += compare_shots({"old": old, "new": new}, base, args.shots.split(","), work)
    sys.exit(1 if count else 0)


if __name__ == "__main__":
    main()
