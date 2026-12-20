---
title: "PortSwigger: User Role Controlled by Request Parameter"
subtitle: "Web Security Academy · Access control"
date: 2026-11-26T09:00:00+01:00
description: "The admin flag lived in a cookie called Admin. I changed false to true and walked into /admin."
tags: ["portswigger", "web", "access-control", "cookies", "lab"]
aliases: ["/posts/portswigger-user-role-request-parameter/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | PortSwigger Web Security Academy |
| **Topic** | Access control |
| **Difficulty** | Apprentice |
| **Skills** | Cookie analysis, privilege escalation, broken access control |

## Overview

I opened Burp for this one, then ended up solving it in the browser's DevTools. Sometimes the fastest tool is the one already open.

The lab gave me a normal user account. I logged in and landed on the account page. Nothing looked strange on the page itself.

## The cookie

I looked at the cookies for the site. Two stood out:

```text
Admin=false
session=<session cookie value>
```

`Admin=false` is not a subtle name. I changed it to `true`, reloaded the page, and opened `/admin`.

The admin panel loaded. I deleted `carlos` and the lab was solved.

You can do the same thing in Burp Repeater by editing the `Cookie` header, or with a browser cookie editor. DevTools was enough here because I only needed to change one value.

## Why this works

The application trusted a role flag stored on the client. Cookies come from the browser, so the browser can change them.

An admin flag looks harmless when it says `false` on a normal account. It is still just a value in a request, and a value in a request can be edited.

## What I take from it

- Look at every cookie after login. Names like `Admin`, `Role`, `is_staff` or `user_level` are worth testing.
- Try changing the value to `true`, `1`, `admin`, or a value you saw on another account. Then check the admin route again.
- A role in a cookie is not a role. The server should read the role from a server-side session or database and check it on every admin request.

## What I'd do differently next time

I would test the cookie change in two places: the `/admin` page and the API calls the admin panel makes. Sometimes the page route is checked and the API behind it is not.

Lab link: [User role controlled by request parameter](https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter)
