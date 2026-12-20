---
title: "HTB: Sequel"
subtitle: "Linux · Very easy"
date: 2026-12-07T12:00:00+01:00
description: "MySQL was exposed on port 3306 with no authentication. A quick enum of databases and tables found the flag."
tags: ["htb", "linux", "mysql", "database"]
aliases: ["/posts/htb-sequel/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hack The Box |
| **Difficulty** | Very easy |
| **Operating system** | Linux |
| **Skills** | MySQL enumeration, unauthenticated database access |

## Overview

Sequel is a database box. The service is MySQL on port 3306 and it does not ask for a password.

## Enumeration

The scan showed one service:

```text
3306/tcp open mysql
```

I connected with the MySQL client:

```bash
mysql -h <target> -u root
```

It logged in without a password.

## Reading the database

Inside MySQL, the usual commands are enough:

```sql
SHOW DATABASES;
USE htb;
SHOW TABLES;
```

There were two tables I cared about:

```sql
DESCRIBE users;
SELECT * FROM users;
DESCRIBE config;
SELECT * FROM config;
```

The `users` table contained a user entry and the `config` table contained the flag.

## Why this works

The database was reachable from the network and the root account had no password. That is a configuration mistake, not an exploit.

Once you can connect to MySQL as root, every database on the server is available. There is no application layer in the way.

## What I take from it

- Check every port, not only the web ports. Databases are often forgotten.
- Try connecting without a password and with common defaults like `root` / empty.
- Learn the few MySQL commands you will use constantly: `SHOW DATABASES`, `USE`, `SHOW TABLES`, `DESCRIBE`, `SELECT`.
- The fix is network access control and a strong root password, or removing remote root login entirely.

## What I'd do differently next time

I would check `@@version` and `SHOW VARIABLES` to see whether file read or write is possible. On some MySQL setups, an exposed database can lead to file access or code execution.

Machine: [HTB — Sequel](https://app.hackthebox.com/machines/Sequel)
