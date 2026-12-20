---
title: "Hacker101: Web in Depth Notes"
subtitle: "Web fundamentals from the Hacker101 CTF session"
date: 2026-11-30T12:00:00+01:00
description: "Short notes on the web basics that keep coming up in CTFs and bug bounty: requests, cookies, HTML parsing, MIME sniffing, SOP and CSRF."
tags: ["hackerone", "hacker101", "web", "notes"]
aliases: ["/posts/hacker101-web-in-depth-notes/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Hacker101 CTF session notes |
| **Type** | Study notes |
| **Topics** | HTTP, cookies, HTML, SOP, CSRF |

## HTTP request basics

Every web test starts with a request and a response. The parts I look at most:

- **Method and path** — `GET /login`, `POST /api/update`.
- **Headers** — `Cookie`, `Authorization`, `Content-Type`, `Host`, `Origin`, `Referer`, custom headers.
- **Body** — form data or JSON. This is where parameters and object IDs usually live.
- **Status code** — and the response length. A changed length often means something changed in the app.

## Cookies

Cookies are sent by the browser on every request to the matching domain. That makes them useful for sessions and dangerous when they hold trust decisions.

Things I check:

- `Secure` — only sent over HTTPS.
- `HttpOnly` — not readable by JavaScript. Helps against XSS cookie theft.
- `SameSite` — reduces cross-site sending in modern browsers.
- The actual value. Is it a session ID, a role flag, a username, or a serialised object?

If a cookie contains something like `Admin=false` or a base64 value, decode it and see what the app trusts.

## HTML parsing

Browsers are forgiving. If a page does not parse cleanly, the browser still tries to make sense of it. That is why injection depends on context.

A payload inside a tag attribute is different from a payload inside a `<script>` block. Quote breaking, event handlers and tag context matter:

```html
"><img src=x onerror=alert(1)>
```

Checking the rendered HTML around your input is more useful than throwing payloads at random.

## MIME sniffing and encoding sniffing

Browsers try to guess content types when the server does not set a clear `Content-Type`. Content sniffing can turn an uploaded text file into something the browser treats as HTML.

Encoding matters too. If the browser and the server disagree about UTF-7 or other encodings, filtering can be bypassed. Modern browsers are better about this now, but old apps and file upload features still make it relevant.

## Same-Origin Policy

The Same-Origin Policy stops one origin from reading responses from another origin in the browser. Origin is the scheme, host and port together.

SOP protects reading, not sending. A page can send a request to another origin, but it should not be able to read the response. CORS decides when it can. That is why CORS misconfigurations are worth testing: the server can open the door by returning the wrong `Access-Control-Allow-Origin`.

## CSRF

CSRF is the opposite of SOP in a way. The browser sends cookies to the target even when the request comes from another site.

A CSRF attack works when a state-changing request is accepted based only on the session cookie and there is no CSRF token or origin check. Things to test:

- Removing the CSRF token.
- Sending a token from another session.
- Changing the request method.
- Changing the content type, such as a form post instead of JSON.

## Reporting

The session also covered report quality. The difference between a good report and a bad one is usually the same: a clear reproduction and a clear impact.

A good report has the request, the response, the steps, and what an attacker can actually do with it. A bad report is just a screenshot with "XSS found".

That is the part I keep coming back to. The bug is only half the work. The report is how it gets fixed.
