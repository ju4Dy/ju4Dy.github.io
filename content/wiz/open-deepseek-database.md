---
title: "Wiz Masterclass: Open DeepSeek Database"
subtitle: "Bug Bounty Masterclass · Case study 1 · ClickHouse"
date: 2026-12-13T09:00:00+01:00
description: "An unauthenticated ClickHouse instance on port 8123. The HTTP play interface allowed SQL queries without a password."
tags: ["wiz", "bug-bounty", "case-study", "clickhouse", "misconfiguration"]
aliases: ["/posts/wiz-open-deepseek-database/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 1 — Open Deepseek Database |
| **Category** | Misconfiguration / Database exposure |
| **Skills** | Port enumeration, nuclei, ClickHouse |

## Overview

The challenge is based on the DeepSeek data leak. A ClickHouse database was exposed with no authentication on a port that normal web scanning does not check.

## Finding the port

The host answered on the web, but the interesting service was on a different port. ClickHouse uses:

```text
8123/tcp  HTTP interface
9000/tcp  native TCP protocol
```

I probed both ports with `httpx`:

```bash
httpx -u http://<target> -p 8123,9000 -status-code -title
```

Port 8123 answered.

## Confirming the misconfiguration

Nuclei has a template for unauthenticated ClickHouse APIs:

```bash
nuclei -u http://<target>:8123 \
  -t http/misconfiguration/clickhouse-unauth-api.yaml
```

It matched. The instance accepted HTTP queries with no credentials.

ClickHouse also has a web play interface at `/play`. I opened it:

```text
http://<target>:8123/play
```

From there I could run SQL directly.

## Querying the database

I listed the database and then read the table the challenge hinted at:

```sql
SELECT * FROM deepleak.log_stream LIMIT 100
```

The result contained the flag.

## Why this works

ClickHouse is an analytics database often used for logs. When it is exposed without authentication, anyone who finds the port can read the data and sometimes write to it.

Standard HTTP enumeration on ports 80 and 443 would never have found it. The bug is a network exposure problem as much as a database problem.

## What I take from it

- Do not only scan 80 and 443. Check common database and service ports, especially on cloud targets.
- `httpx -p` is a quick way to test a list of ports across many hosts.
- Search nuclei templates by product name. Misconfiguration templates catch many of these exposures.
- The fix is binding the database to localhost or a private network and enabling authentication.

## What I'd do differently next time

I would save the full `httpx` output for all hosts and run nuclei against the discovered ports automatically, instead of testing one host at a time.
