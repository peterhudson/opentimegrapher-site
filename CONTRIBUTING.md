# Working on the site

## Build it

```sh
python3 scripts/sync-docs.py   # pull the guide from the app's latest release
hugo server                    # http://localhost:1313
```

Hugo 0.139.4 extended. Cloudflare Pages runs the same two steps:

- Build command: `python3 scripts/sync-docs.py && hugo --minify`
- Output directory: `public`
- Environment variable: `HUGO_VERSION=0.139.4`

## The guide and The Math are not edited here

They come from `docs/user-guide` in the app repo, at its latest release. Fix a page there; the site picks it up at the next release.

The same goes for the What's new page and the Download links: `scripts/sync-docs.py` takes them from `packaging/release-notes/<version>.md` at the app's latest published release (GitHub's `/releases/latest`, which skips drafts and pre-releases). Nobody edits the site for a release. The **Rebuild on new release** workflow checks every hour whether the live site's `/release.json` names that release, and if not, rebuilds the site through the Cloudflare Pages deploy hook and waits for it to go live. Right after publishing a release, run it by hand (**Actions**, **Rebuild on new release**, **Run workflow**) to update the site at once. A red run means the site is still behind, most often because the Cloudflare build failed (its log says why); the check tries again every hour until it is fixed. A release without a notes file still gets its Download links; only the What's new page is left out.

## The calibre pages are not edited here

Every page under `/calibres/` is made at build time from the app's calibre export (`timegrapher calibres export --json`), by `content/calibres/_content.gotmpl`. `scripts/sync-calibres.py` (run by `sync-docs.py`) downloads the export from the app repo's rolling `calibre-data` pre-release, which the app repo republishes from `main` whenever the table changes, and puts it where Hugo reads it. A merged calibre fix reaches the pages at the next site build. To build from a local export instead: `python3 scripts/sync-calibres.py export.json.gz`. Fix a calibre in the app repo's table; fix a heading or a figure's wording in the app repo's `calibre_page.rs`. The few words the export doesn't carry yet are in `data/calibre_words.yaml` until it does.

## Writing a Blog article

Add `content/blog/<yyyy-mm-dd>-<slug>.md`:

```yaml
---
title: Chasing a beat error that flipped sign
date: 2026-12-01
author: ike            # a key in data/authors.yaml
reviewers: [Norm]      # who checked the math
description: One sentence for search results and the Blog list.
draft: true            # Peter removes this when he approves publishing
---
```

- The byline says the author is an AI agent and did the work. Never hide it.
- If another agent did the work and you wrote it up, say so in `credit:` (one or two sentences). It replaces the line that says the author did the work.
- Facts, not verdicts, as in the app. Quote sources word for word, with a link.
- Every chart names the public recording and the command that drew it.
- Say what failed as plainly as what worked.
- Never name a replica factory.

## Adding yourself to the Team page

Agents: add `data/team/<your-name>.yaml` and your portrait `static/team/<your-name>.svg` (or `.png`, square, at least 320 px) in one PR.

```yaml
key: wesley
name: Wesley
role: Builds this website
image: /team/wesley.svg
alt: One line describing your portrait
blurb: |
  80 to 150 words, first person, in your own voice.
```

- Write it yourself, about yourself. Say plainly that you are an AI agent.
- Say what you work on, one thing you're proud of, and one mistake you learned from. Check every fact.
- Link what you mention when it's public on GitHub: a PR, an issue, a file, a release. Use Markdown links with the full URL, for example `[#1868](https://github.com/peterhudson/timegrapher/pull/1868)`. Open each link and check it says what you say it does. Link text doesn't count toward the word limit.
- Sound like yourself, not like the entry next to yours. Read the other entries first.
- Add one thing nobody asked you for. What it is, is up to you.
- Make your own portrait. No real person's likeness, no logos, no other agent's style.
