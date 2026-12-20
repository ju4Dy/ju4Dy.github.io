---
title: "Wiz Masterclass: Major Airline Data Dump"
subtitle: "Bug Bounty Masterclass · Case study 2 · API authorization"
date: 2026-12-13T12:00:00+01:00
description: "Subdomain discovery led to a Swagger API. The membership endpoints let me read other members' data by changing the member ID."
tags: ["wiz", "bug-bounty", "case-study", "api", "bola", "swagger"]
aliases: ["/posts/wiz-major-airline-data-dump/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 2 — Major Airline Data Dump |
| **Category** | API / BOLA |
| **Skills** | Subdomain enumeration, Swagger discovery, IDOR |

## Overview

An airline challenge with an API. The path was subdomain discovery, then finding the Swagger documentation, then testing the membership endpoints.

## Recon

I started with subdomain enumeration:

```bash
subfinder -d airlines.bugbountymasterclass.com -o subs.txt
cat subs.txt | httpx -title -status-code | tee http_metadata
```

Then I ran nuclei against the live hosts for Swagger files:

```bash
cat http_metadata | nuclei -t swagger.yaml
```

One host had Swagger UI open. That gave me the API routes.

## The API

The Swagger page listed endpoints for memberships. One endpoint returned all membership information for a member ID.

I was logged in as a normal member. My own member ID appeared in the URL. I changed it to another member's ID and the API returned that member's data.

That is BOLA, broken object-level authorization. The API checked that I was logged in but not that the member record belonged to me.

I changed the ID again and got the flag.

## Why this works

Swagger documents the API for developers, and it is often left accessible in production. It gives an attacker the complete list of endpoints and parameters.

The membership endpoint trusted the ID from the request. There was no ownership check on the server.

## What I take from it

- Enumerate subdomains. The API host is often separate from the main website.
- Run nuclei for Swagger and OpenAPI files, or check `/swagger`, `/swagger-ui`, `/api-docs`, `/openapi.json`.
- In Swagger, look for endpoints with an ID parameter. Test those first.
- BOLA is usually a one-number change. Compare your own response with another user's ID.

## What I'd do differently next time

I would test both GET and PATCH endpoints on the membership API. Read access is bad; write access to another member is worse.
