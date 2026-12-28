"""Check the portal and, when available, adjacent component checkouts."""
import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
REPOS = {"eeg-db", "eegdb-storage", "eegdb-codec", "eegdb-studio", "eeg-simulator"}
FENCE = re.compile(r"^```([^\n]*)\n(.*?)^```$", re.M | re.S)
LINK = re.compile(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"')


def anchors(path):
    body = FENCE.sub("", path.read_text())
    ids = set(re.findall(r'<a id="([^"]+)"', body))
    for heading in re.findall(r"^#+ (.+)$", body, re.M):
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        ids.add(slug)
    return ids


def target(source, url):
    parts = urlsplit(url)
    path = unquote(parts.path)
    if not parts.netloc:
        return (source.parent / path).resolve() if path else source
    if parts.netloc not in {"github.com", "raw.githubusercontent.com"}:
        return None
    match = re.fullmatch(r"/EEG-DB/([^/]+)(?:/(?:(?:tree|blob)/)?main/(.*))?", path)
    if not match:
        return None  # External or pinned historical revision.
    repo, name = match.groups()
    folder = ROOT if repo == ".github" else ROOT.parent / repo
    if repo in REPOS and not folder.exists():
        return None
    return (folder / (name or "README.md")).resolve()


def check(strict, examples):
    errors = []
    if strict:
        for repo in REPOS:
            if not (ROOT.parent / repo).is_dir():
                errors.append(f"Missing sibling repository {repo}")

    files = [*ROOT.glob("README*.md")]
    for folder in ["docs", "profile"]:
        files.extend((ROOT / folder).rglob("*.md"))
    links = {}
    for path in files:
        text = path.read_text()
        links[path] = set()
        if text.count("```") % 2:
            errors.append(f"{path}: unclosed code fence")
        for md, html in LINK.findall(FENCE.sub("", text)):
            url = md or html
            dest = target(path, url)
            if path.parent == ROOT / "profile" and not url.startswith("https://"):
                errors.append(f"{path}: relative profile URL {url}")
            if dest is None:
                continue
            links[path].add(dest)
            fragment = unquote(urlsplit(url).fragment)
            if not dest.exists() or (fragment and dest.is_file() and fragment not in anchors(dest)):
                errors.append(f"{path.relative_to(ROOT)}: broken link {url}")
        for language, code in FENCE.findall(text):
            if language == "python":
                compile(code, str(path), "exec")
            if language == "bash":
                subprocess.run(["bash", "-n"], input=code, text=True, check=True)
        if examples and "en" not in path.relative_to(ROOT).parts and path.name != "README.en.md":
            for code in re.findall(r"<!-- run -->\n```python\n(.*?)```", text, re.S):
                subprocess.run([sys.executable, "-c", code], check=True)

    pairs = [(ROOT / "README.md", ROOT / "README.en.md"),
             (ROOT / "profile/README.zh-CN.md", ROOT / "profile/README.md")]
    zh, en = ROOT / "docs/zh-CN", ROOT / "docs/en"
    names = {p.relative_to(folder) for folder in (zh, en) for p in folder.rglob("*.md")}
    for name in names:
        pairs.append((zh / name, en / name))
        for folder, index in zip((zh, en), pairs[0]):
            path = folder / name
            parent = index if name.name == "README.md" or len(name.parts) == 1 else path.parent / "README.md"
            if path not in links.get(parent, set()) or parent not in links.get(path, set()):
                errors.append(f"Missing navigation between {parent} and {path}")
    for a, b in pairs:
        if a not in links.get(b, set()) or b not in links.get(a, set()):
            errors.append(f"Missing language pair or switch: {a}, {b}")
        elif FENCE.findall(a.read_text()) != FENCE.findall(b.read_text()):
            errors.append(f"Different code blocks: {a}, {b}")
    for svg in (ROOT / "profile/assets").rglob("*.svg"):
        ElementTree.parse(svg)
    if errors:
        sys.exit("\n".join(errors))
    print(f"Checked {len(files)} pages and {len(pairs)} language pairs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="require all sibling projects")
    parser.add_argument("--examples", action="store_true", help="run marked Python examples")
    args = parser.parse_args()
    check(args.strict, args.examples)
