---
title: "TryHackMe — Advent of Cyber 2025: Day 24"
subtitle: "TryHackMe · Web · Working with curl"
date: 2026-12-05T12:00:00+01:00
description: "A curl practice room: POST requests, cookie jars, a tiny password loop and a User-Agent bypass."
tags: ["thm", "tryhackme", "web", "curl"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | TryHackMe — Advent of Cyber 2025 |
| **Day** | 24 |
| **Skills** | curl, cookies, brute force, User-Agent bypass |

## Overview

Day 24 was a curl practice server with a few small tasks. It was not a full box, just a set of endpoints that needed the right curl flags.

## POST requests

The root page told me to send a POST to `/post.php`:

```bash
curl -X POST -d "username=user&password=user" http://<target>/post.php
```

The first attempts returned "Invalid credentials". I added the form field that the real login form sent:

```bash
curl -i -X POST -d "username=admin&password=admin&submit=Login" http://<target>/post.php
```

The response returned a login success message and a flag.

## Cookies

The next task needed a cookie jar:

```bash
curl -c cookies.txt -d "username=admin&password=admin" http://<target>/post.php
curl -b cookies.txt http://<target>/cookie.php
```

The first request saved the `PHPSESSID` cookie. The second sent it back and returned a welcome message with another flag.

I had a small confusion at first: a request to `session.php` returned "Invalid credentials". The working endpoint was the one the challenge pointed at. Reading the page text properly matters.

## A small password loop

A shell script looped through a short password list:

```text
admin123
password
letmein
secretpass
```

The script found the correct one and printed it.

## User-Agent bypass

`ua_check.php` returned `403` for a normal request:

```http
Blocked: Only internalcomputer useragents are allowed.
```

I set the User-Agent:

```bash
curl -A "internalcomputer" http://<target>/ua_check.php
```

That returned the welcome message. Then another endpoint, `agent.php`, accepted a different value:

```bash
curl -A "TBFC" http://<target>/agent.php
```

That returned the final flag.

## Why this works

None of the checks were real security controls:

- The login form was just a POST with hidden fields.
- The "protected" page trusted a cookie the client stored.
- The User-Agent check compared a client-controlled header.

## What I take from it

- `curl -c` and `curl -b` are easier than copying cookies by hand. Use a jar file.
- Always test headers like User-Agent, Referer and X-Forwarded-For when a page has an access rule.
- When a request fails, compare it with the browser request. Hidden form fields are a common difference.

## What I'd do differently next time

I would use `curl -v` from the first request. Seeing the full headers and redirects would have explained the endpoint mix-up faster.

Room: [TryHackMe — Advent of Cyber 2025](https://tryhackme.com/)
