---
title: "Wiz Masterclass: 0-Click Account Takeover via Cookie Switching"
subtitle: "Bug Bounty Masterclass · Case study 9 · Session management"
date: 2026-12-17T09:00:00+01:00
description: "A staging site and a production site shared the same session handling. A session cookie from staging was accepted on production."
tags: ["wiz", "bug-bounty", "case-study", "session", "ato"]
aliases: ["/posts/wiz-cookie-switching-ato/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 9 — 0-Click Account Takeover via Cookie Switching |
| **Category** | Session management |
| **Skills** | Cookie analysis, environment separation |

## Overview

A router reseller runs a staging site and a production site. The challenge asks whether they are actually separate.

The vulnerability is improper session handling across environments.

## The two sites

The challenge gives two hosts:

```text
stage.router-resellers.bugbountymasterclass.com
prod.router-resellers.bugbountymasterclass.com
```

I logged in on the staging site and inspected the session cookie.

## Moving the cookie

I took the session cookie I received from staging and used it on the production site.

```http
GET / HTTP/1.1
Host: prod.router-resellers.bugbountymasterclass.com
Cookie: session=<staging-session-value>
```

Production accepted the staging session. I was logged in to production with the account I had on staging. The flag was available from the production side.

That is a 0-click account takeover. No victim has to click a link or enter anything. Whoever can create an account on staging can move that session to production.

## Why this works

Both environments shared the same session secret or session store, and the production app accepted a session that was issued for staging.

Staging accounts are easier to create and often less protected. If staging sessions work on production, the production auth boundary is gone.

## What I take from it

- When you see two environments, test the session cookie from one on the other.
- Look at cookie names, signing keys, domains and session IDs. Do they change between environments?
- A staging account should not map to a production identity.
- The fix is separate secrets and separate session stores for each environment.

## What I'd do differently next time

I would test whether a production session works on staging as well. The direction of the session reuse matters for explaining the risk.
