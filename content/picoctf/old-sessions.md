---
title: "picoCTF: OLD SESSIONS"
subtitle: "picoCTF 2026 · Web Exploitation"
date: 2026-12-02T12:00:00+01:00
description: "There was a sessions page on the challenge site. It listed an admin session, I used that session cookie to log in and got the flag."
tags: ["picoctf", "ctf", "web", "sessions", "authentication"]
aliases: ["/posts/picoctf-old-sessions/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | picoCTF 2026 |
| **Category** | Web Exploitation |
| **Skills** | Session analysis, cookie reuse |

## Overview

This challenge was about old sessions that were still valid.

## Recon

I opened the challenge site and logged in with the account I was given. The usual session cookie was set after login.

The hint in the challenge name was "sessions". I checked the common paths and found:

```text
/sessions
```

The page was not protected. It listed sessions, and one of them belonged to an admin user.

## Using the admin session

I captured the login request in Burp so I could see how the session cookie was sent:

```http
GET / HTTP/1.1
Host: <challenge-host>
Cookie: session=<my-session-value>
```

Then I took the admin session value from the sessions page, replaced my cookie with it, and sent the request again.

I was logged in as the admin user. The home page had the flag.

## Why this works

The application stored sessions in a way that exposed them to other users. Once the session value was visible, it worked like a password.

A session ID is a bearer token. Whoever has it is treated as the user. If the app shows session values in a listing, or leaves old admin sessions valid, it does not matter how strong the password was.

## What I take from it

- Look for routes like `/sessions`, `/admin/sessions`, `/debug` and `/api/sessions` when a challenge is about sessions.
- Try session values from other accounts, especially admin. You can do this in the browser cookie editor or Burp.
- Logging out should invalidate a session on the server. Old sessions sitting around is a real finding too.

## What I'd do differently next time

I would check whether the admin session still worked after the admin logged out. That tells you whether the app only deleted the cookie on the client or actually revoked it on the server.

Challenge: [picoCTF](https://picoctf.org/)
