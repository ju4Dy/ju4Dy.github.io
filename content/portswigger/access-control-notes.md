---
title: "PortSwigger: Access Control Notes: Vertical, Horizontal and Everything Between"
subtitle: "Web Security Academy · Study notes"
date: 2026-11-28T09:00:00+01:00
description: "My notes from the access control topic: authentication vs authorization, BOLA and BFLA, and the common ways access control breaks."
tags: ["portswigger", "web", "access-control", "notes"]
aliases: ["/posts/portswigger-access-control-notes/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | PortSwigger Web Security Academy |
| **Topic** | Access control |
| **Type** | Study notes |

## The short version

Three different things get mixed up all the time:

- **Authentication** checks who you are.
- **Session management** remembers that you already logged in.
- **Access control** decides what you are allowed to do.

Most access control bugs come from a server checking the first two and forgetting the third.

## Vertical and horizontal

**Vertical access control** is about levels. A normal user should not reach an admin function. When this breaks it is often called BFLA, broken function-level authorization.

**Horizontal access control** is about records. Two users at the same level should not see each other's data. When this breaks it is called IDOR or BOLA, broken object-level authorization.

**Context-dependent access control** depends on state. A checkout step should not be available before the cart step. A password reset token should not work after it has been used.

## How it breaks in practice

### Unprotected functionality

The admin page exists, has no check on the server, and is only hidden in the UI. The path might be in `robots.txt`, in JavaScript, or found with a wordlist.

### Roles stored in user-controlled places

A role flag in a cookie, hidden form field or query parameter can be edited by the client. The app then trusts the edited value.

### Missing object checks

The endpoint loads `?id=123` and returns it without checking who owns record 123. Unpredictable IDs help a little, but they are often leaked in links or API responses.

### Platform and routing mistakes

A proxy rule or URL path trick can reach an admin route while the app's check only covered the normal path. Things like `X-Original-URL` and `X-Rewrite-URL` are worth knowing about in older setups, though many frameworks handle them now.

### Method and endpoint gaps

The page route has a check, but the API endpoint behind it does not. Or `GET` is protected while `POST` is not.

## What I test on every app

1. Map the roles and the routes for each role.
2. Try the admin routes as a low-privilege user, directly and through the API.
3. Change every object ID I see in URLs, JSON, cookies and headers.
4. Look for role fields in requests and try adding them.
5. Compare status codes, response lengths and response bodies. A `302` does not always mean the request failed.

## Bottom line

The UI is a suggestion. The server has to enforce the rule on every request. If the server trusts an ID, a role, or a path from the client, it is not access control; it is a hint.

Resource: [PortSwigger — Access control](https://portswigger.net/web-security/access-control)
