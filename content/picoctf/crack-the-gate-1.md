---
title: "picoCTF: Crack the Gate 1"
subtitle: "picoCTF · Web Exploitation"
date: 2026-12-01T09:00:00+01:00
description: "A ROT13 comment in the page source described a temporary header bypass. Sending X-Dev-Access: yes was enough to get through the login."
tags: ["picoctf", "ctf", "web", "rot13"]
aliases: ["/posts/picoctf-crack-the-gate-1/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | picoCTF |
| **Category** | Web Exploitation |
| **Status** | Retired challenge |
| **Skills** | Source review, ROT13, HTTP header manipulation |

## Overview

The challenge had a login form and nothing else on the page. No credentials were given. The hint was in an HTML comment.

## Recon

I opened the page and looked at the source. There was a comment near the top that looked like garbled text:

```html
<!-- ABGR: Wnpx - grzcbenel olcnff: hfr urnqre "K-Qri-Npprff: lrf" -->
```

The words looked like English letters shifted by half the alphabet. `ABGR` immediately looked like `NOTE` under ROT13, and `Wnpx` looked like `Jack`.

I pasted it into CyberChef and ran ROT13. It decoded to a note from a developer:

```text
NOTE: Jack - temporary bypass: use header "X-Dev-Access: yes"
```

That is a backdoor in plain sight. The developer had left a temporary login bypass using a custom header, and it was still in production.

## Using the header

I went back to the login form, turned on Burp, and sent the login request with the header added:

```http
POST /login HTTP/1.1
Host: <challenge-host>
Content-Type: application/x-www-form-urlencoded
X-Dev-Access: yes

username=test&password=test
```

The server let the request through. The response contained the flag.

## Why this works

The login handler trusted a header for authentication. Headers are sent by the client, so anyone who knows the name and value can set it.

The comment was a hint, but the header itself is the vulnerability. The code should never let a client header bypass a password check.

## What I take from it

- Read HTML comments. Developers leave test notes, debug hints and old code comments in pages more often than they should.
- Suspicious text can be simple encoding. ROT13 is a good first guess when letters look scrambled but the pattern looks like English.
- Custom headers like `X-Dev-Access`, `X-Forwarded-For` and `X-Original-URL` are worth testing on login and admin endpoints.

## What I'd do differently next time

I would try the header on the login endpoint first, then check whether it also unlocks other pages. A dev bypass often applies to more than the one form.

Challenge: [picoCTF](https://picoctf.org/)
