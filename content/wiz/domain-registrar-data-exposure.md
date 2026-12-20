---
title: "Wiz Masterclass: Domain Registrar Data Exposure"
subtitle: "Bug Bounty Masterclass · Case study 3 · Exposed files"
date: 2026-12-14T09:00:00+01:00
description: "A forgotten folder left accessible on a registrar's site. Content discovery found it, and the files inside were never meant to be public."
tags: ["wiz", "bug-bounty", "case-study", "content-discovery", "ffuf"]
aliases: ["/posts/wiz-domain-registrar-data-exposure/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 3 — Domain Registrar Data Exposure |
| **Category** | Exposed directory / files |
| **Skills** | Content discovery, ffuf |

## Overview

The challenge description points at the simplest kind of exposure: a forgotten folder or directory that was left accessible on a domain registrar's website.

The finding was based on a real critical issue where customer data and internal documents were exposed.

## Content discovery

I did not spend long on the homepage. When the hint is "a leftover folder", the useful tool is a directory wordlist.

I ran `ffuf` against the host:

```bash
ffuf -u https://<target>/FUZZ \
  -w ~/.config/wordlists/onelistforallmicro.txt \
  -mc 200,301,302
```

I filtered for `200`, `301` and `302` so redirects and real directories both showed up. One path stood out because it returned a healthy response instead of the same error page as everything else.

## What was exposed

Opening the path showed a directory listing or index of files. The files were internal business documents and customer-related data that should not have been public.

The flag for the challenge was in one of those exposed files.

## Why this works

Files get uploaded or copied into the web root during deployments and never get removed. If the directory is reachable and listing is enabled, or the file names are guessable, the content is public.

This is the same class of bug as leaving a backup archive or `.env` file in `/static` or `/backup`.

## What I take from it

- Run content discovery on the root domain, not only the login page and API.
- Check common sensitive paths: `/backup`, `/files`, `/uploads`, `/old`, `/internal`, `/docs`, `/.env`, `/.git`.
- Use the status code filter carefully. A `301` or `302` can still lead to a real file.
- Look at directory listings. If a folder is browsable, the problem is already serious.

## What I'd do differently next time

I would add extensions to the ffuf wordlist (`-e .zip,.pdf,.bak,.sql,.txt`) so files that are not in the base list are also found.
