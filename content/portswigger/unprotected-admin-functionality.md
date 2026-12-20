---
title: "PortSwigger: Unprotected Admin Functionality"
subtitle: "Web Security Academy · Access control"
date: 2026-11-25T09:00:00+01:00
description: "A small lab with a familiar lesson: hiding an admin route does not protect it. The path was in robots.txt and the panel had no login check."
tags: ["portswigger", "web", "access-control", "lab"]
aliases: ["/posts/portswigger-unprotected-admin-functionality/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | PortSwigger Web Security Academy |
| **Topic** | Access control |
| **Difficulty** | Apprentice |
| **Skills** | robots.txt, content discovery, broken access control |

## Overview

Some labs teach a new tool. This one is a reminder to read the files people normally skip.

The target was a small shop with a login page. I signed in with the lab account and clicked around for a bit. No admin link, no obvious hint, nothing in the UI that said "administrator". So I did what most people do first: I changed `/login` to `/admin` just to see what came back. It was not useful.

Then I checked `robots.txt`.

## Finding the path

`/robots.txt` had one line that mattered:

```text
User-agent: *
Disallow: /administrator-panel
```

That is a hint, not a defence. The file exists to tell crawlers what not to index. It does not check who is allowed to open the page.

I went to `/administrator-panel` directly. The admin panel loaded. The user list was there, including `carlos`. I deleted the user and the lab was solved.

## Why this works

The admin route had no authorization check on the server. It was simply not linked from the normal UI. Once you know the path, there is nothing else in the way.

This happens outside labs too. A route gets built for an admin feature, someone hides the menu item, and everyone assumes it is protected. It is still reachable if you know the URL.

## What I take from it

- Always read `/robots.txt`. It is quick and it occasionally gives you the exact path you need.
- Open the path in a fresh session without logging in. The UI should not be the thing deciding who can see what.
- Content discovery tools will find `/administrator-panel` anyway, so hiding the route is not access control.

## What I'd do differently next time

I would compare the response code and length for a real admin page, a login redirect and a `404`. That makes the panel easier to spot when `robots.txt` does not help.

Lab link: [Unprotected admin functionality](https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality)
