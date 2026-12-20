---
title: "PortSwigger: User ID Controlled by Request Parameter with Unpredictable User IDs"
subtitle: "Web Security Academy · Access control"
date: 2026-11-27T12:00:00+01:00
description: "The user IDs were GUIDs instead of usernames, so I had to find carlos's ID somewhere else first. The authorization check was still missing."
tags: ["portswigger", "web", "access-control", "idor", "bola", "guid", "lab"]
aliases: ["/posts/portswigger-user-id-unpredictable-ids/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | PortSwigger Web Security Academy |
| **Topic** | Access control (BOLA / IDOR) |
| **Difficulty** | Apprentice |
| **Skills** | GUID discovery, parameter tampering, horizontal privilege escalation |

## Overview

The previous lab used usernames in the URL, so the test was easy. This one uses GUIDs. You cannot guess the identifier. You have to find it first.

The authorization bug is the same.

## Finding carlos's GUID

I logged in and opened my account page. The URL had an `id` parameter with a long value, something like:

```text
/my-account?id=<my-guid>
```

For carlos, the ID was not written anywhere obvious. I checked the blog posts instead. Each post has an author link, and the author link points to that user's account page with their GUID in the URL.

So I opened a post written by `carlos`, found the link, and copied the GUID from the href.

Then I requested:

```text
/my-account?id=<carlos-guid>
```

The page returned carlos's account details and his API key. Lab solved.

## Why this works

GUIDs are hard to guess, but they are not secret. The application shows them in links, author pages and API responses.

The server still used the value from the request to decide which account to return. It did not check that the authenticated user matched that account.

Unpredictable identifiers reduce the chance of blind enumeration. They do not fix missing object-level authorization.

## What I take from it

- When an ID looks random, look for it in the response body, links, JS files and related objects. Here the blog author link gave it away.
- Follow the same parameter across the whole app. A GUID shown on a public page can be used on a private account endpoint.
- Test the API directly with the ID you found. The HTML page is not the only place the object is loaded.

## What I'd do differently next time

I would collect all GUIDs from the page in one pass (author links, API responses, hidden fields) before testing each one. It is faster than going back and forth for every request.

Lab link: [User ID controlled by request parameter with unpredictable user IDs](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids)
