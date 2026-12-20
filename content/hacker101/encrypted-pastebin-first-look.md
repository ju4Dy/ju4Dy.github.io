---
title: "Hacker101: Encrypted Pastebin: First Look"
subtitle: "Hacker101 CTF · Web / Crypto · Hard"
date: 2026-11-30T09:00:00+01:00
description: "I started the hard Encrypted Pastebin challenge. An empty post parameter returned a traceback that explained how the link is decrypted."
tags: ["hackerone", "hacker101", "ctf", "web", "crypto"]
aliases: ["/posts/hacker101-encrypted-pastebin-first-look/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hacker101 CTF |
| **Difficulty** | Hard |
| **Category** | Web / Crypto |
| **Status** | In progress — first flag only |

## Overview

Encrypted Pastebin is one of the harder Hacker101 challenges. I have not finished it yet. This post covers what I found on the first step, mainly because the error was useful.

## Sending an empty post

The challenge creates paste links with a `post` parameter. I sent the page with the parameter empty:

```bash
curl "https://<instance>.ctf.hacker101.com/?post="
```

The application threw a Python traceback. It showed that the value is decoded by a function called `decryptLink`, and that the script is running Python 2.7 with the `Crypto` library.

The traceback ended with:

```text
ValueError: IV must be 16 bytes long
```

The first flag was in that response.

## What the traceback tells us

A few useful things come out of one error:

- The `post` value is decrypted with AES in CBC mode.
- The code calls `AES.new(staticKey, AES.MODE_CBC, iv)`.
- There is an IV check, and it failed because my input was empty.
- The decrypted value is passed to `json.loads`.

So the flow is roughly: take the `post` value, decrypt it with a static key, parse the result as JSON, and render the paste.

## What I need for the next part

I stopped at the first flag. The remaining part needs a proper look at how the ciphertext is built and whether the application lets me create or edit encrypted values.

From the traceback, the areas to test next are:

- How the IV is handled. AES-CBC with a controllable IV can turn into a bit-flipping problem.
- How the JSON is parsed after decryption. If the plaintext can be changed, the JSON structure might be changed too.
- Whether the generated links are predictable or whether the app leaks anything about the key.

I do not have the full solution yet, so I am not going to pretend I do.

## What I take from it

- Error messages can explain the whole architecture in one response. Read tracebacks properly instead of only grabbing the flag.
- A crypto challenge becomes easier when you know the mode and the data format. Here the error gave both.
- For a hard challenge, write down the flow first and test one part at a time.

## What I'd do differently next time

I would copy the full traceback and the ciphertext into notes before moving on. By the time I come back to the next step, the exact request and response are more useful than memory.

Challenge: [Hacker101 CTF — Encrypted Pastebin](https://ctf.hacker101.com/)
