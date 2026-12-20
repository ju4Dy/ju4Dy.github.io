---
title: "Hacker101: A Little Something to Get You Started"
subtitle: "Hacker101 CTF · Web · Trivial"
date: 2026-11-28T12:00:00+01:00
description: "A trivial warm-up: the background image was referenced in the source, I opened it directly, and the flag was sitting in the response."
tags: ["hackerone", "hacker101", "ctf", "web"]
aliases: ["/posts/hacker101-a-little-something/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hacker101 CTF |
| **Difficulty** | Trivial |
| **Category** | Web |
| **Skills** | Source review, direct file access |

## Overview

This is the first Hacker101 CTF challenge and it does not try to be hard. It is a warm-up for looking at the page instead of only using it.

## Recon

I opened the challenge URL and got a mostly empty page. Nothing in the visible content stood out, so I checked the page source.

The source referenced an image called `background.png`. That name comes from the page's styling, and it is loaded as a normal static file.

The hint was small but clear: the page is telling the browser where its background lives.

## Getting the flag

I put `background.png` at the end of the challenge URL and requested it directly.

The image response included the flag. That was the whole challenge.

## Why this works

Static files are still part of the attack surface. A file that is referenced by the page can be requested directly, and sometimes it contains more than the designer intended.

Here the flag was simply placed in a file that was linked from the page. There was no authentication, no clever route and no hidden parameter.

## What I take from it

- Read the page source on every challenge and every real target. Images, scripts, CSS and comments all count.
- If a path is referenced, try opening it directly. Do not assume it is only meant to be used as a background or a stylesheet.
- Warm-up challenges are worth doing properly. The habit matters more than the difficulty.

## What I'd do differently next time

I would use the browser Network tab as well as View Source. It shows every file the page loads, including images and scripts that are easy to miss in the HTML.

Challenge: [Hacker101 CTF](https://ctf.hacker101.com/)
