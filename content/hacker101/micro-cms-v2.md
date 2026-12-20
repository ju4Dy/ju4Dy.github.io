---
title: "Hacker101: Micro-CMS v2"
subtitle: "Hacker101 CTF · Web · Moderate"
date: 2026-11-29T12:00:00+01:00
description: "Micro-CMS v2 adds a login form. I tested the page routes for broken access control, bypassed login with SQL injection, and looked at how the edit route handled HTTP methods."
tags: ["hackerone", "hacker101", "ctf", "web", "sqli", "access-control"]
aliases: ["/posts/hacker101-micro-cms-v2/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hacker101 CTF |
| **Difficulty** | Moderate |
| **Category** | Web |
| **Skills** | Broken access control, SQL injection, auth bypass, HTTP methods |

## Overview

Micro-CMS v2 looks like v1 until you notice the login form. The pages still use numeric IDs and the edit route is still the interesting part.

## Broken access control on page IDs

I started with the page routes. Changing the page number in the URL gave different responses, and one of the direct page routes was not protected the way it should have been. The note in my session was the same as v1: the developer forgot to protect the direct route to a page.

This gave the first flag.

There is no clever payload here. The lesson is to change every page ID you see and read the response.

## Login bypass with SQL injection

Then I moved to `/login`. The login endpoint was vulnerable to SQL injection in the username field.

The payload I used:

```text
' UNION SELECT 'pass' AS password FROM admins WHERE '1'='1
```

Password field:

```text
pass
```

The query returns a row where the password column is `pass`, so the login logic accepts it. I was logged in and got another flag.

This is an authentication bypass, not an IDOR. The login form is checking a query result instead of safely comparing credentials.

## Method handling on the edit route

The interesting part came after logging in.

The edit page was normally reached with a GET request. I tested the same route with `curl` and a `POST` request while using my session cookie:

```bash
curl -X POST -b "session=PASTE_YOUR_COOKIE_HERE" \
  https://<instance>.ctf.hacker101.com/page/edit/1
```

The response contained a flag. In this version the route behaved differently depending on the HTTP method, and the POST path did not enforce the same check as the page route.

This is a good reminder that authorization is not just about the URL. It also depends on the method and the handler that receives it.

## Dumping the login credentials

I ran `sqlmap` against the login form to confirm the injection and dump the database:

```bash
sqlmap -u "https://<instance>.ctf.hacker101.com/login" \
  --data="username=test&password=test" \
  --batch --dump --dbms=mysql
```

The dump returned a user row with a plaintext password, which gave another flag.

## What I take from it

- Test page IDs, edit routes and delete routes separately. A protection on one route does not mean the others are protected.
- Try login forms with SQL injection manually before reaching for a tool. The `UNION SELECT` payload above is a good one when the login query returns a password column.
- Test HTTP methods on the same route: GET, POST, PUT, PATCH, DELETE. A handler can exist for one method without the checks that exist on another.
- Save the exact request when you find a flag. It makes the writeup and the report much easier to write.

## What I'd do differently next time

I would test the route with and without the session cookie to see which check is actually doing the work. That tells you whether the problem is authentication or authorization.

Challenge: [Hacker101 CTF — Micro-CMS v2](https://ctf.hacker101.com/)
