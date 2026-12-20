---
title: "picoCTF: where are the robots"
subtitle: "picoCTF · Web Exploitation"
date: 2026-12-03T12:00:00+01:00
description: "The challenge name is a hint. I checked robots.txt, found a disallowed page, and the flag was there."
tags: ["picoctf", "ctf", "web", "robots"]
aliases: ["/posts/picoctf-where-are-the-robots/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | picoCTF |
| **Category** | Web Exploitation |
| **Skills** | robots.txt, content discovery |

## Overview

This is a classic first-step challenge. The title tells you where to look: robots.

## Checking robots.txt

I opened the site root and then loaded:

```text
/robots.txt
```

The file had a `Disallow` entry pointing at a page:

```text
User-agent: *
Disallow: /<hidden-page>
```

A `Disallow` rule means "crawlers, do not index this". It does not mean the page is protected.

## Opening the page

I requested the path from the `Disallow` line:

```text
https://<challenge-host>/<hidden-page>
```

The page loaded and contained the flag.

This is the same pattern as the PortSwigger unprotected admin lab. The file that is meant to keep search engines away is sometimes the file that tells you where to go.

## Why this works

`robots.txt` is public. Anyone can read it. It is not an access control mechanism and it was never meant to be one.

## What I take from it

- Read `robots.txt` on every web challenge and every real target.
- Check `sitemap.xml` right after. It can list pages that are not linked from the home page.
- A path in `robots.txt` is a lead, not a finding. You still have to open it and see whether it is protected.

## What I'd do differently next time

I would add the discovered path to my notes and run content discovery around the same directory. Related files and backups sometimes sit in the same folder.

Challenge: [picoCTF](https://picoctf.org/)
