---
title: "TryHackMe: Brooklyn Nine Nine"
subtitle: "TryHackMe · Linux · Easy"
date: 2026-12-05T09:00:00+01:00
description: "Anonymous FTP, a stego hint in the source, stegseek, SSH as holt, and a sudo nano escape with GTFOBins."
tags: ["thm", "tryhackme", "linux", "ftp", "steganography", "privesc"]
aliases: ["/posts/tryhackme-brooklyn-nine-nine/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | TryHackMe |
| **OS** | Linux |
| **Difficulty** | Easy |
| **Skills** | FTP enumeration, steganography, SSH, GTFOBins |

## Overview

Brooklyn Nine Nine is a classic beginner box. The path is FTP to steganography to SSH to a sudo misconfiguration.

## Enumeration

`nmap` showed three services:

```text
21/tcp  open  ftp
22/tcp  open  ssh
80/tcp  open  http
```

Anonymous FTP was allowed. I logged in and found one file, `note_to_jake.txt`. The note contained a hint that led toward the web side and the SSH user `jake`.

The web page source had an HTML comment:

```html
<!-- Have you ever heard of steganography? -->
```

That comment pointed at the image on the page.

## Steganography

I downloaded the image and ran `stegseek` on it:

```bash
stegseek brooklyn99.jpg
```

StegSeek found the passphrase `admin` and extracted a text file. The text contained a password for `holt`.

I logged in over SSH as `holt` and read the user flag.

## Privilege escalation

`sudo -l` showed that `holt` could run `/bin/nano` as root.

`nano` is in GTFOBins. From inside nano:

1. Press `Ctrl+R` and then `Ctrl+X`.
2. Run the escape command:

```bash
reset; sh 1>&0 2>&0
```

That gives a root shell. I read the root flag.

## Why this works

The room chains three small weaknesses:

- Anonymous FTP exposed a note.
- The image had an embedded file with a password.
- `sudo` allowed `nano`, and an editor can execute commands.

The sudo rule is the root cause. Allowing a text editor as root is basically allowing a shell.

## What I take from it

- Check `robots.txt`, source comments and page notes. The stego hint was an HTML comment.
- `stegseek` is fast for password-protected images. Try it on every challenge image.
- Run `sudo -l` early. Any editor, file viewer or scripting tool in the list is worth checking on GTFOBins.

## What I'd do differently next time

I would run `sudo -l` right after getting the SSH shell instead of exploring the home directory first. The privesc path was one command away.

Room: [TryHackMe — Brooklyn Nine Nine](https://tryhackme.com/)
