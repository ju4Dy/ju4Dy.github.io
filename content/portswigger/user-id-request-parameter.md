---
title: "PortSwigger: User ID Controlled by Request Parameter"
subtitle: "Web Security Academy · Access control"
date: 2026-11-27T09:00:00+01:00
description: "The account page took a username in the URL. I changed my username to carlos and the page returned his API key."
tags: ["portswigger", "web", "access-control", "idor", "bola", "lab"]
aliases: ["/posts/portswigger-user-id-request-parameter/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | PortSwigger Web Security Academy |
| **Topic** | Access control (BOLA / IDOR) |
| **Difficulty** | Apprentice |
| **Skills** | Parameter tampering, horizontal privilege escalation |

## Overview

This is the classic object-level authorization test. The page told the server which account I wanted by name, and the server believed it.

I logged in with the lab account and opened my account page. The URL looked like this:

```text
/my-account?id=wiener
```

The page showed my API key.

## Changing the identifier

I replaced my username with the other user's name:

```text
/my-account?id=carlos
```

The page loaded and showed `carlos`'s account details, including his API key. That solved the lab.

You can make the same change with Burp Suite by intercepting the request and editing the query string.

## Why this works

The application used the `id` parameter to look up the account, but it did not check that the authenticated user owned that account.

Authentication was working. I was logged in as who I said I was. Authorization was missing. The server never asked "is this your account?"

This is usually called IDOR when the object is referenced directly, and BOLA in API security language when it is an object-level authorization failure.

## What I take from it

- Find every place the app references an account, order, file or record by ID. Change it and watch the response.
- Try the ID in the URL, the JSON body, headers, hidden form fields and cookies.
- Do not stop when the page returns a redirect or an error. Compare body length and content; sometimes the data is still in the response.
- Access control has to be checked on the server for every request, and it has to compare the object owner to the authenticated user.

## What I'd do differently next time

I would check whether the same `id` value is used in API calls on the page. If the HTML page is protected but the API behind it is not, that is an even cleaner finding.

Lab link: [User ID controlled by request parameter](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter)
