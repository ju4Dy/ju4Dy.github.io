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
| Theme toggle, copy buttons, search | `assets/js/main.js` |
| Cover cards & post OG images generator | `scripts/gen-images.py` |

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

### Covers, thumbnails and social images

Every writeup gets a branded cover thumbnail (shown in lists) and its own 1200x630 Open Graph image for social sharing. After adding a new writeup, run:

```bash
python3 scripts/gen-images.py
```

This creates `static/thumbs/<section>/<slug>.png` and `static/og/<section>/<slug>.png`. If you skip it, the post still works — it just falls back to the site default OG image and no thumbnail.

### Search

The header has a built-in client-side search (click the magnifier, or press `/` or `Ctrl/Cmd+K`). It reads `/index.json`, which Hugo regenerates automatically from all content — no service or setup needed.

### Analytics (optional, off by default)

Privacy-friendly analytics uses GoatCounter (no cookies). Create a free account, then set `goatcounterCode` in `hugo.toml`:

```toml
goatcounterCode = "your-subdomain"
```

Leave it empty to collect nothing.

### Colours and themes

Design tokens live at the top of `assets/css/main.css`:

- **Light theme:** cream background (`#faf5e9`) with a cool blue accent (`#2563eb`).
- **Dark theme:** oxdf-style charcoal (`#1d1d1d`), light text and blue links (`#6aa9f5`).

The theme toggle remembers the choice and updates the browser theme colour.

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

## Security

### What is already in place

- **HTTPS only** on GitHub Pages (Let's Encrypt, HSTS, HTTP→HTTPS redirect). TLS 1.0/1.1 disabled.
- Content is rendered with Goldmark **`unsafe = false`**, so raw HTML in Markdown is escaped.
- `scripts/check-content.py` blocks dangerous raw HTML (`<script>`, `on*=`, `javascript:`, etc.) outside code blocks. It runs automatically in `.github/workflows/deploy.yml` before every build.
- `static/.well-known/security.txt` — vulnerability contact info.
- No third-party runtime scripts or fonts; search index (`/index.json`) contains only public page content.
- GitHub Actions pinned to commit SHAs, minimal permissions, plus Dependabot for Actions updates (`.github/dependabot.yml`).
- All external `target="_blank"` links carry `rel="noopener"`.

Run the content check locally before publishing:

```bash
python3 scripts/check-content.py
```

### Recommended: Cloudflare in front (free plan)

Cloudflare gives security headers, HSTS with `includeSubDomains`, DNSSEC and optional WAF/bot protection. Steps:

1. Add `jundy.pw` to Cloudflare, keep the existing GitHub Pages DNS records:
   - `A` `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` `www` → `ju4Dy.github.io`
2. Change nameservers at Namecheap to Cloudflare's.
3. SSL/TLS mode: **Full (strict)**; proxy ON (orange clouds).
4. Rules → Transform Rules → Modify Response Header (or Response Header Rules) — add:

```text
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
Cross-Origin-Opener-Policy: same-origin
Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; upgrade-insecure-requests
```

   If you enable GoatCounter analytics later, add `https://gc.zgo.at` to `script-src` and `https://*.goatcounter.com` to `connect-src` (or keep analytics off).
   Test with `Content-Security-Policy-Report-Only` first if you want to watch for violations.
5. SSL/TLS → Edge Certificates → HSTS: enable, max-age 12 months, include subdomains (only enable preload once you are sure every subdomain is HTTPS).
6. Enable DNSSEC in Cloudflare DNS settings and add the DS record at Namecheap if prompted.

### DNS / email hardening

- Add a **CAA** record so only GitHub Pages' CA (Let's Encrypt) can issue certificates:

  ```text
  jundy.pw.  CAA  0 issue "letsencrypt.org"
  ```

- If `@jundy.pw` email forwarding is **not used**, remove the MX records (`eforward*.registrar-servers.com`) and the SPF TXT record to reduce spoofing surface.
- If forwarding **is used**, add DMARC and tighten SPF after testing:

  ```text
  _dmarc.jundy.pw.  TXT  "v=DMARC1; p=quarantine; rua=mailto:enitanabubakar78@gmail.com; fo=1"
  jundy.pw.         TXT  "v=spf1 include:spf.efwd.registrar-servers.com -all"
  ```

### GitHub / account hardening

- Enable 2FA on GitHub, secret scanning + push protection, and branch protection on `main`.
- Replace the account-wide SSH key with a repository **deploy key** scoped to `ju4Dy.github.io` (preferably with a passphrase), or remove it when not needed.
- Consider replacing the public Gmail address with an alias (e.g. `contact@jundy.pw`) or a contact form.

## Useful commands

```bash
hugo new content htb/my-machine.md   # create a writeup from the template
hugo server -D                        # preview locally including drafts
hugo --gc --minify                    # production build into public/
git status                            # see what changed
git add . && git commit -m "..." && git push
```
