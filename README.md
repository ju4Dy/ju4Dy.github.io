# Jundy's blog

Personal security blog — built with [Hugo](https://gohugo.io/) and deployed to GitHub Pages.

Live site: <https://jundy.pw/>

Sections: **Writeups** (grouped by platform), **Cheatsheets**, **Articles**, **Tags**, **About**, **Contact**.

---

## Quick start (local preview)

```bash
cd ~/blog
hugo server -D
```

Open <http://localhost:1313>. The `-D` flag includes drafts. Stop with `Ctrl+C`.

---

## Where content lives

| What | File(s) |
| --- | --- |
| Hack The Box writeups | `content/htb/*.md` |
| TryHackMe writeups | `content/tryhackme/*.md` |
| PortSwigger writeups | `content/portswigger/*.md` |
| Wiz Masterclass writeups | `content/wiz/*.md` |
| Hacker101 writeups | `content/hacker101/*.md` |
| picoCTF writeups | `content/picoctf/*.md` |
| Proving Grounds writeups | `content/proving-grounds/*.md` |
| OverTheWire notes | `content/overthewire/*.md` |
| oreAPI notes | `content/oreapi/*.md` |
| CTF writeups / notes | `content/ctf/*.md` |
| Cheatsheets | `content/cheatsheets/*.md` |
| Articles | `content/articles/*.md` |
| Writeups hub (platform list) | `content/writeups/_index.md` |
| Section intros | `content/<section>/_index.md` |
| About page (bio, experience, capabilities, certs) | `content/about.md` |
| CV PDF (About download button) | `static/Jundy-CV.pdf` |
| Arsenal page | `content/arsenal.md` |
| Log timeline | `content/log.md` |
| Contact links | `content/contact.md` |
| Site name, hero, socials, stats, menu | `hugo.toml` |
| Colors, fonts, spacing | `assets/css/main.css` |
| Theme toggle, copy buttons | `assets/js/main.js` |

---

## Add a writeup

```bash
cd ~/blog
hugo new content htb/new-machine.md
```

Edit the front matter:

```yaml
---
title: "HTB: New Machine"
subtitle: "Linux · Easy"
date: 2026-12-20T10:00:00+01:00
description: "One or two sentences shown in the list and in search."
tags: ["htb", "linux", "web", "privesc"]
draft: false
---
```

- `draft: true` → only visible locally with `hugo server -D`.
- `draft: false` → published on the next push.
- Tags auto-create tag pages and appear on the Tags page.
- Write normal Markdown below the front matter. Use triple backticks with a language for highlighted code and a copy button.

For another platform, use its folder, e.g. `content/tryhackme/new-room.md`, `content/portswigger/new-lab.md`, `content/ctf/event-name.md`.

### Add a cheatsheet or article

```bash
hugo new content cheatsheets/my-cheatsheet.md
hugo new content articles/my-article.md
```

### Adding images

Put images in `static/images/` and reference them with a leading slash:

```markdown
![alt text](/images/my-image.png)
```

They are served at `https://jundy.pw/images/my-image.png`.

### Adding a new platform

1. Create `content/<platform>/_index.md` with a `title` and short intro.
2. Add writeups in `content/<platform>/`.
3. Add the platform to `groups` in `content/writeups/_index.md` so it appears on the Writeups hub.
4. Add the section name to `$writeupSections` in `layouts/partials/header.html` so the Writeups nav stays highlighted.

---

## Publishing a new post

```bash
cd ~/blog
git add .
git commit -m "Add writeup: htb-new-machine"
git push
```

GitHub Actions builds the site and deploys it in about 1–2 minutes.

---

## One-time GitHub Pages setup (already done)

The site is served at **https://jundy.pw/** from the GitHub repository **`ju4Dy.github.io`** with GitHub Actions as the Pages source. DNS is on Namecheap:

- `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
- `CNAME` for `www` → `ju4Dy.github.io`
- Pages custom domain: `jundy.pw`, Enforce HTTPS on

The workflow lives in `.github/workflows/deploy.yml`. You don't need to touch it.

---

## Useful commands

```bash
hugo new content htb/my-machine.md   # create a writeup from the template
hugo server -D                        # preview locally including drafts
hugo --gc --minify                    # production build into public/
git status                            # see what changed
git add . && git commit -m "..." && git push
```
