---
title: "OffSec Challenge: Reading an Access Log That Shows SSH Key Exfiltration"
subtitle: "Log analysis · Incident review"
date: 2026-12-12T12:00:00+01:00
description: "A tutorial challenge about reading access.log. A path traversal request returned an SSH private key with a 200 response."
tags: ["log-analysis", "ctf", "linux", "incident-response"]
aliases: ["/posts/offsec-granulent-access-log/"]
draft: false
---
|  |  |
| --- | --- |
| **Type** | Log analysis challenge |
| **Skills** | Access log review, path traversal, incident reconstruction |

## Overview

The challenge provided a tutorial file and an access log. The questions were about what happened in the log, not about exploiting a live service.

## Tools used

I opened the tutorial text and then started reading the log. The useful lines came from filtering for paths that looked unusual:

```bash
cat access.log | grep -E "\.ssh|id_rsa|\.\./"
```

## What the log showed

One client made a request to a plugin path with traversal sequences:

```text
192.168.1.101 - - [...] "GET /public/plugins/welcome/../../../../../../../../home/dave/.ssh/id_rsa HTTP/1.1" 200 1678
```

Two details matter:

- The path tries to escape the web root and read `/home/dave/.ssh/id_rsa`.
- The server returned `200` with a body size of `1678` bytes.

A `200` response means the file was served. If the server had blocked the traversal, the log would show `403` or `404`.

## What this means

The attacker downloaded Dave's private SSH key. With that key, they can log in to the server as Dave:

```bash
ssh -i id_rsa dave@<server-ip>
```

From there they can pivot and attempt privilege escalation.

The correct fix is to stop path traversal, not to hide the key file. The web server should not be able to read any user's `.ssh` directory.

## What I take from it

- In a log review, look for `200` responses on paths with `../`.
- File size can confirm that the sensitive file was returned.
- A private key in a home directory is a credential. If the web server can read it, the server is already compromised.

## What I'd do differently next time

I would build a small timeline from the log (source IP, timestamp, path, status code, size) so the incident is easy to explain in a report.
