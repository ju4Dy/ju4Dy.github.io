---
title: "Crack the ZIP: Nested Archive and GPG"
subtitle: "Forensics · Archive and GPG walkthrough"
date: 2026-12-12T09:00:00+01:00
description: "A zip inside a zip, a password crack with fcrackzip, a binwalk extraction and a GPG key. A short forensics walkthrough."
tags: ["forensics", "ctf", "zip", "gpg", "binwalk"]
aliases: ["/posts/crack-the-zip-walkthrough/"]
draft: false
---
|  |  |
| --- | --- |
| **Challenge** | Crack the ZIP |
| **Type** | Forensics / Archive |
| **Skills** | fcrackzip, binwalk, GPG |

## Overview

The challenge gives you a ZIP file and asks for the secret word inside. The archive is nested and the final message is encrypted with GPG.

## Walking through the archive

I started with the basic checks:

```bash
unzip -l crackme.zip
file crackme.zip
zip -T crackme.zip
```

I extracted it into a clean directory:

```bash
mkdir -p ~/Desktop/crackme_extracted
unzip -v crackme.zip -d ~/Desktop/crackme_extracted/
```

Inside was another archive, `gpg_1593559828557.zip`.

## Cracking the password

`fcrackzip` with rockyou found the password for the outer archive:

```bash
fcrackzip -u -D -p /usr/share/wordlists/rockyou.txt crackme.zip
```

It was `harrypotter`. I unzipped with that password:

```bash
unzip -P harrypotter crackme.zip
```

## Finding the hidden files

I ran `binwalk` on the inner zip:

```bash
binwalk ~/Desktop/crackme_extracted/crackme/gpg_1593559828557.zip
binwalk -e ~/Desktop/crackme_extracted/crackme/gpg_1593559828557.zip
```

`binwalk` found embedded data worth extracting. I also unzipped the inner archive:

```bash
unzip ~/Desktop/crackme_extracted/crackme/gpg_1593559828557.zip -d ~/Desktop/gpg_extracted/
```

The extracted folder had two files:

```text
message.gpg
tryhackme.key
```

## Decrypting the message

I imported the key and decrypted the message:

```bash
gpg --import ~/Desktop/gpg_extracted/tryhackme.key
gpg --decrypt ~/Desktop/gpg_extracted/message.gpg
```

The decrypted message contained the secret word.

## What I take from it

- Check archives with `file`, `unzip -l` and `zip -T` before extracting.
- Nested archives are common in forensics challenges. Keep going until the structure makes sense.
- `binwalk` finds embedded files that `unzip` will miss.
- A GPG key in the same folder as a message is not a challenge. Make sure real backups do not store the key next to the ciphertext.

## What I'd do differently next time

I would extract each layer into its own directory from the start. It avoids mixing files from different levels.

Challenge: [Crack the ZIP](https://tryhackme.com/)
