---
title: "Wiz Masterclass: SSRF on a Major Gaming Company"
subtitle: "Bug Bounty Masterclass · Case study 6 · SSRF to Cloud Metadata"
date: 2026-12-15T12:00:00+01:00
description: "A content service fetched files from a URL path. Pointing it at 169.254.169.254 returned an IAM role name from the cloud metadata service."
tags: ["wiz", "bug-bounty", "case-study", "ssrf", "aws", "metadata"]
aliases: ["/posts/wiz-ssrf-gaming-company/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 6 — SSRF Vulnerability on Major Gaming Company |
| **Category** | SSRF |
| **Skills** | SSRF, AWS metadata, Burp Suite |

## Overview

A gaming company's content service fetches resources from URLs. The challenge is to make the server fetch something on its internal network.

The target is the cloud metadata service at `169.254.169.254`.

## The endpoint

The content service had an API endpoint that served staged files for a module and version:

```text
/api/content/v2/module/<module-id>/version/2/staged-files/<file-id>.uplugin
```

The last part of the path selected the file to fetch. I captured the request in Burp and looked at how the server handled the path.

The file parameter was used to build a server-side request. It did not restrict where the path could point.

## Pointing it at metadata

I replaced the file part of the path with the metadata address:

```text
169.254.169.254/latest/meta-data/iam/security-credentials/
```

The server fetched it and returned the response. That listed the IAM role attached to the instance:

```text
content-service-role
```

From there the metadata service can return temporary credentials for that role:

```text
169.254.169.254/latest/meta-data/iam/security-credentials/content-service-role
```

That solved the challenge.

## Why this works

The content service took a server-side path and fetched it without validating the destination. An internal IP address is just another URL to the server.

The metadata endpoint on `169.254.169.254` is only reachable from inside the instance. SSRF turns a remote web request into a request from inside the cloud network.

## What I take from it

- When a feature fetches remote content, test the destination. Try localhost, internal IP ranges and cloud metadata addresses.
- On AWS look for `169.254.169.254`; on GCP `metadata.google.internal`; on Azure the metadata IP.
- Check whether the response comes back to you or only affects status codes. Blind SSRF needs an out-of-band listener.
- The fix is allow-listing destinations and blocking link-local and private ranges.

## What I'd do differently next time

I would try requesting the role credentials right after seeing the role name, without going back to the browser. That confirms the full impact faster.
