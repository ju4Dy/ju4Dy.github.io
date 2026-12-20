---
title: "TryHackMe: Lo-Fi"
subtitle: "TryHackMe · Web · Local File Inclusion"
date: 2026-12-04T09:00:00+01:00
description: "A simple LFI room. The page loaded a file based on a URL value, and traversal up to /etc/passwd returned the flag."
tags: ["thm", "tryhackme", "web", "lfi"]
aliases: ["/posts/tryhackme-lo-fi/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | TryHackMe |
| **Category** | Web / Local File Inclusion |
| **Difficulty** | Easy |
| **Skills** | Path traversal, LFI |

## Overview

Lo-Fi is a short room about local file inclusion. The page takes a file name and includes it on the server. There is no filter worth speaking of.

## Testing the file parameter

The page loaded content based on a value in the URL. My first request was the normal absolute path:

```text
/etc/passwd
```

I then tried traversal from the web root:

```text
../../../../etc/passwd
```

The page returned the contents of `/etc/passwd`. The flag was in the response as well.

That was the room solved.

## Why this works

The application passes user input to a file include function without restricting it to an allowed directory. The user controls the path, so the user can walk out of the intended folder.

`/etc/passwd` is the usual first proof for LFI because it is readable on most Linux systems and the output is easy to recognise. It is not the end of the test.

## What I take from it

- When a parameter looks like a file name or page name, try `/etc/passwd` and traversal sequences.
- Try absolute paths and relative traversal. Some filters block `../` but forget absolute paths.
- If `../` is stripped, try encodings and different depths: `....//`, URL encoding, and more `../` than you think you need.
- LFI can become worse than reading files. If the app logs input or includes sessions, log poisoning can lead to code execution.

## What I'd do differently next time

I would check whether the page can include PHP wrappers such as `php://filter` and whether it can read application source. Reading the source usually shows the next step.

Room: [TryHackMe — Lo-Fi](https://tryhackme.com/)
