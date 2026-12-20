---
title: "picoCTF: Cookie Monster Secret Recipe"
subtitle: "picoCTF · Web Exploitation"
date: 2026-12-01T12:00:00+01:00
description: "The login page set a cookie that looked like encoded text. Decoding it revealed the flag."
tags: ["picoctf", "ctf", "web", "cookies"]
aliases: ["/posts/picoctf-cookie-monster-secret-recipe/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | picoCTF |
| **Category** | Web Exploitation |
| **Skills** | Cookie inspection, base64 decoding |

## Overview

This challenge is a small reminder to look at cookies before spending time on the login form.

## Recon

I opened the challenge page and saw a login form. I tried a few random credentials and watched the response in Burp.

The server set a cookie on the response:

```http
Set-Cookie: secret_recipe=<encoded value>; Path=/
```

The value ended with `=` and had the usual base64 look: mixed letters, numbers and padding. It did not look like a random session token.

## Decoding the cookie

I copied the cookie value and decoded it with base64:

```bash
echo '<cookie value>' | base64 -d
```

The decoded text contained the flag.

## Why this works

The application put something it considered secret in a cookie and only encoded it. Encoding is not encryption. Anyone can read a cookie their own browser receives, and base64 is trivial to reverse.

This challenge is simple, but the real-world version is not rare. Cookies have held API keys, internal IDs, plan names and even serialised objects.

## What I take from it

- Inspect every cookie after login and after visiting key pages.
- If a value looks like base64, decode it. Try URL-decoding first if it contains `%` characters.
- Do not assume a cookie is opaque because the server set it. The server sent it to the browser, so it is not a secret from the user.

## What I'd do differently next time

I would decode all cookies at once instead of one at a time. On a bigger app, a quick script or an extension saves time.

Challenge: [picoCTF](https://picoctf.org/)
