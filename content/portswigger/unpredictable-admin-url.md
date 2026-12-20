---
title: "PortSwigger: Unprotected Admin Functionality with Unpredictable URL"
subtitle: "Web Security Academy · Access control"
date: 2026-11-25T12:00:00+01:00
description: "The admin path is random this time, but the page's JavaScript hands it to the browser. A short lab on why hidden URLs are not access control."
tags: ["portswigger", "web", "access-control", "javascript", "lab"]
aliases: ["/posts/portswigger-unpredictable-admin-url/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | PortSwigger Web Security Academy |
| **Topic** | Access control |
| **Difficulty** | Apprentice |
| **Skills** | Source review, JavaScript analysis, broken access control |

## Overview

The previous lab gave the admin path away in `robots.txt`. This one removes that hint and makes the path random.

Same weak spot, different hiding place.

## Looking at the response

I logged in with the lab account and checked the page. No admin links, and `robots.txt` had nothing useful this time.

So I opened Burp and looked at the HTML response for the page I was already on. I was not looking for a special request yet. I wanted to see what the browser was being told to load.

One of the scripts in the response referred to a path shaped like this:

```text
/admin-<random-suffix>
```

I copied the suffix from my own response, put it together with `/admin-`, and loaded it in the browser. The admin panel opened. I deleted `carlos` and the lab was solved.

The suffix is different for every lab instance, so copying it from a writeup will not work. It only means something inside the response from your own instance.

## Why this works

The admin panel still had no authorization check. The only protection was a path that was hard to guess.

But the application sent that path to the browser in JavaScript. If the client knows the route, the user can read it too. A random path stops guessing. It does not stop reading.

## What I take from it

- Read the JavaScript on the page. Route names, API endpoints and feature flags end up in bundles and inline scripts all the time.
- In Burp, the response tab is as useful as the request tab. The answer here was in the HTML and JS, not in a parameter.
- An unpredictable URL can slow someone down. It cannot replace a check on the server.

## What I'd do differently next time

I would search the response for words like `admin`, `panel` and `delete` instead of reading the script line by line. On a larger app that saves a lot of time.

Lab link: [Unprotected admin functionality with unpredictable URL](https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url)
