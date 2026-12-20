---
title: "HTB: Crocodile"
subtitle: "Linux · Very easy"
date: 2026-12-08T09:00:00+01:00
description: "Anonymous FTP, two files, feroxbuster, and admin credentials found in the web content."
tags: ["htb", "linux", "ftp", "web"]
aliases: ["/posts/htb-crocodile/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hack The Box |
| **Difficulty** | Very easy |
| **Operating system** | Linux |
| **Skills** | FTP enumeration, directory brute force, web login |

## Overview

Crocodile is a web box with anonymous FTP. The two services are meant to be used together.

## Enumeration

The scan showed:

```text
21/tcp open ftp     vsftpd 3.0.3
80/tcp open http    Apache httpd 2.4.41 (Ubuntu)
```

Anonymous FTP was enabled. I logged in and found two files in the share.

One of the files gave me information about the web application. The other was less useful at first. After reading both, I moved to port 80.

## Web enumeration

The web page was a simple login application. I ran feroxbuster to look for directories and files:

```bash
feroxbuster -u http://<target>:80
feroxbuster -u http://<target>:80 -x .log,.txt,.zip,.php,.bak,.sql,.pdf,.png,.jpg,.html,.conf
```

The scan found the login area and eventually gave me the credentials used to sign in:

```text
admin:<password>
```

I logged in as `admin`. The dashboard contained the flag.

## Why this works

The list of failures is short:

- FTP allowed anonymous login and left files exposed.
- The web app had a discoverable login path.
- Credentials were stored or exposed in a place reachable from the web.

Each finding is small. Together they are enough to get in.

## What I take from it

- Run directory brute force with extensions. The default wordlist alone missed files that the extension list found.
- Read every file from FTP, even the one that looks like a notice or a log.
- Try the credentials you find on the web login. People reuse values between services.

## What I'd do differently next time

I would check for backup files (`.bak`, `.old`, `.zap`, `.sql`) earlier. Old copies of a web app often contain credentials.

Machine: [HTB — Crocodile](https://app.hackthebox.com/machines/Crocodile)
