---
title: "Hacker101: Micro-CMS v1"
subtitle: "Hacker101 CTF · Web · Easy"
date: 2026-11-29T09:00:00+01:00
description: "A small CMS with page IDs and a rich editor. I tested ID changes on the edit endpoint and injected HTML into page content."
tags: ["hackerone", "hacker101", "ctf", "web", "idor", "xss"]
aliases: ["/posts/hacker101-micro-cms-v1/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hacker101 CTF |
| **Difficulty** | Easy |
| **Category** | Web |
| **Skills** | IDOR, access control, stored HTML injection/XSS |

## Overview

Micro-CMS v1 is a tiny content system. You can view pages, create pages, and edit existing ones. The interesting parts are the page IDs and the page editor.

## Recon

The home page listed a couple of pages, and the source pointed to them by number:

```text
/page/1
/page/2
```

There was also a page for creating new content. I opened the pages, then started changing the numbers to see how the app responded. A page ID that did not exist gave a different response from the existing pages, which is normal. The useful part came when I looked at the editing route instead.

## Testing the edit route

The edit URL for page 1 looked like this:

```text
/page/edit/1
```

I was logged in as a normal user. I changed the ID to another value that was not mine and loaded the page.

The response was an `Unauthorized Access` page, but the page still contained a flag. That was one of the challenges.

This is the same idea as the viewing route, except on the editing endpoint. The server checked something, but it did not hide the resource properly, and it leaked a flag in the error path.

## Creating a page

Next I used the create page form and made a page with random content. It worked and appeared in the list.

Then I tested input handling. Plain HTML was accepted:

```html
<b>bold</b>
```

A normal `<script>` tag did not run, so the app was filtering or escaping some input. That is where it gets interesting. I tried event-handler based payloads instead:

```html
<svg onload=alert(1)>
<a href="javascript:alert(1)">click</a>
<button onclick=alert('xss')>click</button>
```

One of the event-handler payloads executed in the page and gave another flag.

In markdown-heavy editors, image syntax is also worth testing:

```html
![x](x" onerror="alert(1))
```

The editor allowed markdown and some HTML. Filtering `<script>` was not enough.

## SQL injection path

I also recorded a SQL injection path during this challenge (there is a SQLi flag), but my notes from that part only show screenshots and the flag, not the full request. I am leaving out exact steps I cannot reproduce rather than guessing.

## What I take from it

- Always test the edit and delete routes, not only the view route. Access control often differs between them.
- An "Unauthorized Access" page can still leak data. Read the whole response.
- If `<script>` is filtered, test other contexts: attributes, event handlers, SVG, markdown image syntax.
- A CMS has two separate problems here: broken object-level authorization and unsafe HTML rendering.

## What I'd do differently next time

I would keep the exact request and response for every flag while solving. It makes the writeup accurate later and helps when reporting.

Challenge: [Hacker101 CTF — Micro-CMS v1](https://ctf.hacker101.com/)
