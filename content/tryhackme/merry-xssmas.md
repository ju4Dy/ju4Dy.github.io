---
title: "TryHackMe: Merry XSSMas"
subtitle: "TryHackMe · Web · Stored and Reflected XSS"
date: 2026-12-06T09:00:00+01:00
description: "A Christmas-themed room with a review form. The comment field rendered HTML, so a script tag stored in a review executed when the page loaded."
tags: ["thm", "tryhackme", "web", "xss"]
aliases: ["/posts/tryhackme-merry-xssmas/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | TryHackMe |
| **Category** | Web / XSS |
| **Difficulty** | Easy |
| **Skills** | Stored XSS, reflected XSS, Burp Suite |

## Overview

Merry XSSMas is a short room built around a review or comment feature. The input is not escaped, so script tags run.

## Stored XSS

I opened the gift review page and looked at the comment form. The request had a few fields:

```http
POST /post/comment HTTP/1.1
Host: <target>
Content-Type: application/x-www-form-urlencoded

postId=3&name=Tony+Baritone&email=tony@example.net&comment=<script>alert(1)</script>
```

I put a script tag in the `comment` field and submitted the form. The review was saved. When the page loaded again, the script ran.

In this room the stored payload was the thing that triggered the challenge flag. I saw it in the alert when the review page rendered.

The important detail is that the comment is stored in the database and shown to anyone who views that post. That makes it stored XSS, not reflected.

## Reflected XSS

There was also a reflected spot. I passed a script payload in a parameter and the page echoed it back in the response:

```html
<script>alert('Reflected Meow Meow')</script>
```

That one only ran in my own browser because the input came from my request.

## Why this works

The application renders user input as HTML instead of escaping it. Browsers cannot tell whether a `<script>` tag came from the developer or from a comment form.

Stored XSS is worse than reflected in most cases. You do not need to trick a specific person into clicking a crafted link. The payload sits on the page and runs for every visitor.

## What I take from it

- Test every text field that is later displayed: comments, profiles, support tickets, file names, review titles.
- Check the response and the rendered page. An input can be safe in the request and unsafe when stored.
- Try both stored and reflected contexts. They need different payloads when filtering is in place.
- The fix is output encoding for the context where the data is rendered, not a blocklist of `<script>`.

## What I'd do differently next time

I would test whether an admin or bot views the comment page. If a privileged user sees the stored input, the impact is much higher than an alert box.

Room: [TryHackMe — Merry XSSMas](https://tryhackme.com/)
