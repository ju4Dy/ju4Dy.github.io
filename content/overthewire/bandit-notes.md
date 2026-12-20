---
title: "OverTheWire: Bandit: Levels 0 to 2"
subtitle: "OverTheWire Wargames · Linux basics"
date: 2026-12-11T09:00:00+01:00
description: "Starting Bandit: SSH basics, reading a file called dash, and handling odd filenames."
tags: ["bandit", "overthewire", "linux", "notes"]
aliases: ["/posts/overthewire-bandit-notes/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | OverTheWire Bandit |
| **Type** | Wargame notes |
| **Topics** | SSH, file reading, shell basics |

## Level 0 to 1

Bandit starts with an SSH login. The connection uses port 2220:

```bash
ssh -p 2220 bandit0@bandit.labs.overthewire.org
```

Once inside, the challenge says the password for the next level is in the home directory. `ls` shows a file called `readme`. Reading it gives the next password:

```bash
cat readme
```

## Level 1 to 2

After logging in as `bandit1`, the home directory contains a file named `-`. That is awkward because `cat -` usually means standard input.

Two ways to read it:

```bash
cat < -
```

or:

```bash
cat ./-
```

Both read the file because the shell now treats the dash as a filename rather than an option.

## What I take from it

- Bandit is a good place to build Linux command habits. The levels are short, but each one points at a real shell detail.
- For filenames starting with `-`, use `./` or redirect with `<`.
- Use `ls -la` so hidden files and odd names show up.

## What I'd do differently next time

I would keep a running notes file from level 0 and paste each command I use. By the later levels the small tricks add up, and it is easier to review your own commands than someone else's walkthrough.

Wargame: [OverTheWire Bandit](https://overthewire.org/wargames/bandit/)
