#!/usr/bin/env python3
"""Pull the user guide, the math chapters and the release notes from the app repo.

The app repo's docs/user-guide is the only copy of these pages, and
packaging/release-notes/<version>.md the only copy of each release's notes.
This script copies them, at a release tag, into content/guide, content/math
and content/whats-new, adds Hugo front matter and rewrites links. It also
writes data/release.json (version and release page) for the Download page.
Run it before `hugo`.

    python3 scripts/sync-docs.py            # the latest published release
    python3 scripts/sync-docs.py v1.0.1     # a given tag or branch
"""
import json, os, re, shutil, subprocess, sys, tempfile, urllib.request

APP_REPO = "https://github.com/peterhudson/timegrapher"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def newest_tag():
    """The tag of the app's latest published release.

    GitHub's /releases/latest skips drafts and pre-releases (such as the
    rolling calibre-data one), so the site never links files that are not
    public yet. If GitHub can't be reached that way, fall back to the highest
    plain vX.Y.Z tag; pre-release tags such as v1.3.0-beta1 never count."""
    try:
        url = urllib.request.urlopen(APP_REPO + "/releases/latest", timeout=30).geturl()
        tag = url.rsplit("/releases/tag/", 1)[1]
        if re.match(r"^v\d+\.\d+\.\d+$", tag):
            return tag
    except (OSError, IndexError):
        pass
    out = subprocess.run(["git", "ls-remote", "--tags", "--refs", APP_REPO],
                         check=True, capture_output=True, text=True).stdout
    tags = [l.split("refs/tags/")[1] for l in out.splitlines()]
    tags = [t for t in tags if re.match(r"^v\d+\.\d+\.\d+$", t)]
    return max(tags, key=lambda t: [int(x) for x in t[1:].split(".")])


def slug(name):
    return name[:-3] if name.endswith(".md") else name


def section_of(name):
    return "math" if re.match(r"m\d+-", name) else "guide"


def order_of(name):
    m = re.match(r"(m?)(\d+)([a-z]?)-", name)
    if not m:
        return 0
    # Plus 1: Hugo reads weight 0 as "no weight" and lists such pages last,
    # so a chapter numbered 0 (m0-..., 00-...) would sink to the end.
    return int(m.group(2)) * 10 + (ord(m.group(3)) - 96 if m.group(3) else 0) + 1


def rewrite_links(text, ref):
    def repl(m):
        label, target = m.group(1), m.group(2)
        path, _, anchor = target.partition("#")
        anchor = "#" + anchor if anchor else ""
        if re.match(r"^[a-z]+:", path) or path == "":
            return m.group(0)
        if path.startswith("images/"):
            return f"]({'/docs-images/' + path[len('images/'):]}{anchor})"
        base = os.path.basename(path)
        if "/" not in path and base.endswith(".md"):
            if base == "README.md":
                return f"](/guide/{anchor})"
            return f"](/{section_of(base)}/{slug(base)}/{anchor})"
        # Anything outside the guide links to the app repo at the same tag.
        full = os.path.normpath(os.path.join("docs/user-guide", path))
        return f"]({APP_REPO}/blob/{ref}/{full}{anchor})"
    return re.sub(r"\]\(([^)\s]+)\)", lambda m: repl(re.match(r"\]\(()(.*)\)", m.group(0))), text)


def convert(src, ref):
    text = open(src, encoding="utf-8").read()
    m = re.search(r"^# (.+)$", text, re.M)
    title = m.group(1).strip() if m else slug(os.path.basename(src))
    if m:
        text = text[:m.start()] + text[m.end():]
    return title, rewrite_links(text.lstrip("\n"), ref)


ISSUE_REF = re.compile(r"(?<![\[\w/])#(\d{2,5})\b")


def write_release(tmp, ref):
    """What's new page for a v* tag; nothing for a branch."""
    if not re.match(r"^v\d+\.\d+\.\d+$", ref):
        return None
    version = ref[1:]
    notes = os.path.join(tmp, "packaging", "release-notes", version + ".md")
    if not os.path.exists(notes):
        return None
    body = open(notes, encoding="utf-8").read().strip() + "\n"
    # Issue numbers in the notes link to the app repo's issues.
    body = ISSUE_REF.sub(lambda m: f"[#{m.group(1)}]({APP_REPO}/issues/{m.group(1)})", body)
    # The notes say "Download the file for your computer below": on the
    # release page the files are below them, so put the links there here too.
    paras = body.split("\n\n")
    at = next((i + 1 for i, p in enumerate(paras) if p.startswith("Download the file")), 0)
    paras.insert(at, "{{< downloads >}}")
    body = "\n\n".join(paras)
    os.makedirs(os.path.join(ROOT, "content/whats-new"), exist_ok=True)
    front = {"title": f"What's new in {version}", "description": f"The release notes for Open Timegrapher {version}.",
             "source": f"{APP_REPO}/blob/{ref}/packaging/release-notes/{version}.md", "sourceKind": "release notes", "docsRef": ref}
    with open(os.path.join(ROOT, "content/whats-new/_index.md"), "w", encoding="utf-8") as f:
        f.write("---\n" + json.dumps(front, ensure_ascii=False) + "\n---\n\n" + body)
    return version


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else newest_tag()
    tmp = tempfile.mkdtemp()
    subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "-q", "--depth", "1", "--branch", ref, APP_REPO, tmp], check=True)
    src_dir = os.path.join(tmp, "docs", "user-guide")
    for d in ("content/guide", "content/math", "content/whats-new", "static/docs-images"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
        os.makedirs(os.path.join(ROOT, d))
    shutil.copytree(os.path.join(src_dir, "images"), os.path.join(ROOT, "static/docs-images"), dirs_exist_ok=True)
    count = {"guide": 0, "math": 0}
    for name in sorted(os.listdir(src_dir)):
        if not name.endswith(".md"):
            continue
        title, body = convert(os.path.join(src_dir, name), ref)
        source = f"{APP_REPO}/blob/{ref}/docs/user-guide/{name}"
        if name == "README.md":
            dest, sec = os.path.join(ROOT, "content/guide/_index.md"), "guide"
            title = "User Guide"
        elif name.startswith("m") and section_of(name) == "math":
            dest, sec = os.path.join(ROOT, "content/math", name), "math"
        else:
            dest, sec = os.path.join(ROOT, "content/guide", name), "guide"
        front = {"title": title, "weight": order_of(name), "source": source, "docsRef": ref}
        with open(dest, "w", encoding="utf-8") as f:
            f.write("---\n" + json.dumps(front, ensure_ascii=False) + "\n---\n\n" + body)
        count[sec] += 1
    with open(os.path.join(ROOT, "content/math/_index.md"), "w", encoding="utf-8") as f:
        f.write('---\n{"title": "The Math", "docsRef": "%s"}\n---\n\n' % ref)
        f.write("How every number is made: what each measure is, how it is computed, "
                "why it is done that way, and what it can't tell you.\n")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    json.dump({"ref": ref, "repo": APP_REPO}, open(os.path.join(ROOT, "data/docs_source.json"), "w"))
    has_notes = write_release(tmp, ref)
    # The Download links need only a release tag, not its notes: a release
    # published without a notes file still gets its links and its tag in
    # /release.json, so the hourly rebuild check goes quiet after one build.
    version = ref[1:] if re.match(r"^v\d+\.\d+\.\d+$", ref) else None
    release = {"version": version, "tag": ref if version else None,
               "page": f"{APP_REPO}/releases/tag/{ref}" if version else f"{APP_REPO}/releases"}
    json.dump(release, open(os.path.join(ROOT, "data/release.json"), "w"))
    shutil.rmtree(tmp, ignore_errors=True)
    notes = f", release notes for {version}" if has_notes else ", no release notes"
    print(f"Synced {count['guide']} guide pages and {count['math']} math chapters{notes} from {ref}")
    # The calibre pages' data (scripts/sync-calibres.py), here so the
    # Cloudflare build command stays the same.
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "sync-calibres.py")], check=True)


if __name__ == "__main__":
    main()
