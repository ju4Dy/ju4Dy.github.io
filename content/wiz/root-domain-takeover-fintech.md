---
title: "Wiz Masterclass: Root Domain Takeover on a Fintech Company"
subtitle: "Bug Bounty Masterclass · Case study 5 · Subdomain takeover"
date: 2026-12-15T09:00:00+01:00
description: "A DNS record pointed to a resource nobody owned anymore. Claiming the dangling resource gave control of the root domain."
tags: ["wiz", "bug-bounty", "case-study", "dns", "subdomain-takeover"]
aliases: ["/posts/wiz-root-domain-takeover-fintech/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 5 — Root Domain Takeover on a Fintech Company |
| **Category** | DNS / Subdomain takeover |
| **Skills** | DNS enumeration, dangling records |

## Overview

The challenge is based on a real finding where an expired DNS record let someone take over a fintech company's domain.

The hint in the description is about services being migrated or shut down while the DNS record stays behind.

## Looking at DNS

When a company shuts down a service, the DNS record may still point to the old provider. If the provider has released the resource, anyone can claim it.

The usual checks are:

```bash
dig <domain> CNAME
dig <domain> A
```

A CNAME pointing to a third-party service (S3, Azure, GitHub Pages, Netlify, etc.) that returns "not found" or "unclaimed" is a lead.

In this challenge the record pointed to an unclaimed resource. I registered or claimed that resource on the provider side, which gave me control of the hostname through the DNS record.

The flag was then available from the claimed resource.

## Why this works

DNS trusts the record, not the content. If `www.company.com` points to an S3 bucket or another service, whoever controls that bucket controls what the domain serves.

For the root domain the impact is larger than a forgotten subdomain. Cookies, links and auth flows that rely on the domain can all be affected.

## What I take from it

- Enumerate DNS records for the main domain and subdomains: A, CNAME, MX, TXT.
- Compare CNAME targets with what the provider says. A missing resource is not harmless.
- Subdomain takeover is not only for old staging subdomains. A root domain record can dangle too.
- The fix is removing the DNS record when the service is decommissioned, and monitoring for dangling records.

## What I'd do differently next time

I would build a small script to resolve every CNAME and check the response from the provider automatically, instead of checking one record at a time.
