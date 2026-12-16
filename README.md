# Jundy's blog

Personal security blog — built with [Hugo](https://gohugo.io/) and deployed to GitHub Pages.

Live site: <https://jundy.pw/>

Sections: **Entries** (writeups/notes), **Arsenal** (tools), **Log** (timeline), **Tags**, **About**, **Contact**.

---

## Quick start (local preview)

```bash
cd ~/blog
hugo server -D
```

Open <http://localhost:1313>. The `-D` flag includes drafts.

Stop the server with `Ctrl+C`.

---

## Add a new post (writeup, CVE/PoC, notes)

```bash
cd ~/blog
hugo new posts/htb-some-machine.md
```

This creates `content/posts/htb-some-machine.md` from the post template.

Edit the top (front matter):

```yaml
---
title: "HTB — Some Machine"
date: 2026-12-15T10:00:00+01:00
subtitle: "Short one-line subtitle (optional)"
description: "One or two sentences shown in the entries list and search results."
summary: "Optional summary."
tags: ["htb", "linux", "privesc"]
draft: false
---
```

- `draft: true` → only visible locally with `hugo server -D`, not published.
- `draft: false` → published on the next push.
- `tags` → auto-creates tag pages like `/tags/htb/` and shows them on the Tags page.

Then write normal Markdown below the front matter:

````markdown
## Enumeration

Nmap found 22/tcp and 80/tcp.

```bash
nmap -sC -sV -oN nmap/initial 10.10.10.10
```

## Foothold

![Screenshot of the admin panel](/images/admin-panel.png)

## Lessons learned

- Always check ...
````

### Adding images

Put images in `static/images/` and reference them with a leading slash:

```markdown
![alt text](/images/my-image.png)
```

They will be available at `https://jundy.pw/images/my-image.png`.

### Code blocks

Use triple backticks with a language for highlighted code and a copy button:

````markdown
```bash
whoami
```
````

---

## Edit existing content

| What | File |
| --- | --- |
| All posts | `content/posts/*.md` |
| Entries page intro | `content/posts/_index.md` |
| About page (bio, experience, capabilities, certs, stats) | `content/about.md` |
| CV PDF (About page download button) | `static/Wajud-Abubakar-CV.pdf` |
| Arsenal page (tools) | `content/arsenal.md` |
| Log timeline | `content/log.md` |
| Contact links | `content/contact.md` |
| Site title, tagline, hero text, social links, stats | `hugo.toml` |
| Colors, fonts, spacing | `assets/css/main.css` (tokens at the top) |
| Light/dark toggle, copy buttons, entry filter | `assets/js/main.js` |

The About, Arsenal, Log and Contact pages use structured lists in their front matter (the YAML between `---` lines). Keep the indentation and quote text that contains colons.

---

## Publishing a new post

```bash
cd ~/blog
git add .
git commit -m "Add writeup: htb-some-machine"
git push
```

GitHub Actions builds the site and deploys it. It usually takes 1–2 minutes.

---

## One-time GitHub Pages setup

The site deploys to `https://ju4dy.github.io/`, so the GitHub repository must be named **`ju4Dy.github.io`**.

1. On GitHub, create a new **public** repository named `ju4Dy.github.io` (empty — no README, no .gitignore).
2. In `~/blog`, connect and push:

   ```bash
   cd ~/blog
   git init -b main
   git add .
   git commit -m "Initial blog"
   git remote add origin https://github.com/ju4Dy/ju4Dy.github.io.git
   git push -u origin main
   ```

   When Git asks for a password, use a **Personal Access Token** (GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens, give it access to the `ju4Dy.github.io` repo with Contents: Read and write). GitHub does not accept your account password over HTTPS.

3. On GitHub, open the repo → **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Go to the **Actions** tab. If the first run failed before Pages was enabled, open it and click **Re-run all jobs** (or push again).
5. The site is served at the custom domain **https://jundy.pw/**:
   - At Namecheap: Domain → **Advanced DNS**:
     - `A` records, host `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
     - `CNAME` record, host `www` → `ju4Dy.github.io`
     - Remove Namecheap's default parking page / URL redirect records
   - GitHub repo → **Settings → Pages → Custom domain**: enter `jundy.pw` → Save, wait for the DNS check, then enable **Enforce HTTPS**.

The workflow lives in `.github/workflows/deploy.yml`. You don't need to touch it.

---

## Useful commands

```bash
hugo new posts/my-post.md     # create a post from the template
hugo server -D                # preview locally including drafts
hugo --gc --minify            # production build into public/
git status                    # see what changed
git add . && git commit -m "..." && git push
```
