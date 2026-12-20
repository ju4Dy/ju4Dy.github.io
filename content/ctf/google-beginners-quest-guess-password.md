---
title: "Google Beginners Quest: Guess the Password"
subtitle: "Google CTF · Begginers Quest · Crypto"
date: 2026-12-11T12:00:00+01:00
description: "The server generated a password with libc rand() seeded by the current time. Brute-forcing a small time window was enough to match it."
tags: ["google-ctf", "ctf", "crypto", "python"]
aliases: ["/posts/google-beginners-quest-guess-password/"]
draft: false
---
|  |  |
| --- | --- |
| **Event** | Google Beginners Quest 2025 |
| **Category** | Crypto |
| **Skills** | PRNG prediction, Python, pwntools |

## Overview

This challenge ran a password service that used a predictable random generator. It gave you part of the password and asked for the full one.

## The weakness

The password was 20 lowercase letters generated with C's `rand()`. The random seed was based on the current time.

The server also sent the first 5 characters of the generated password as a hint. If the seed is time-based, you can regenerate the same password locally for a small range of timestamps and compare the prefix.

## The script

I used `pwntools` for the connection and `ctypes` to call the local libc `rand()` so the output matched the server:

```python
from pwn import *
from ctypes import CDLL
import time

context.log_level = "error"

def generate(libc):
    res = ""
    for _ in range(20):
        res += chr(ord('a') + libc.rand() % 26)
    return res

io = remote("guess-password-easy.2025-bq.ctfcompetition.com", 1337)

io.recvuntil(b"Password is ")
leak = io.recvline().strip()[:5]

libc = CDLL(None)
now = int(time.time())

for delta in range(-10, 11):
    libc.srand(now + delta)
    pwd = generate(libc).encode()

    if pwd[:5] == leak:
        io.sendlineafter(b":", pwd)
        break

io.interactive()
```

I ran the script and it matched the correct seed within the time window. It sent the password and the service returned the flag.

## Why this works

`rand()` is not a security random generator. If the application seeds it with the current time and you know roughly when the process started, the possible keys are a small set.

The 5-character leak made it even easier. It let the script confirm the right seed before sending the full password.

## What I take from it

- In crypto challenges, look for time-based seeds and weak PRNGs before looking for something complex.
- If the server uses the same libc on the same architecture, calling `rand()` locally can reproduce its output.
- A small known prefix turns a big search space into a small loop.

## What I'd do differently next time

I would print `now + delta` for the successful match so the writeup shows the exact seed that worked.

Event: [Google CTF Beginners Quest](https://capturetheflag.withgoogle.com/beginners-quest)
