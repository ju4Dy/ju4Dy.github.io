---
title: "Wiz Masterclass: GitHub Authentication Bypass on a Major CRM"
subtitle: "Bug Bounty Masterclass · Case study 7 · Leaked GitHub token"
date: 2026-12-16T09:00:00+01:00
description: "An employee repository had left a GitHub token in the commit history. Using it to authenticate to the internal GitHub instance worked."
tags: ["wiz", "bug-bounty", "case-study", "github", "secrets"]
aliases: ["/posts/wiz-github-auth-bypass-crm/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 7 — GitHub Authentication Bypass on Major CRM |
| **Category** | Exposed secrets / GitHub |
| **Skills** | GitHub search, commit history, token reuse |

## Overview

The challenge asks you to search GitHub for `bugbountymasterclass.com` and find what an employee committed by mistake.

The hint is about developers referencing their work domain in personal repositories.

## Searching GitHub

I searched GitHub for the company's domain. An employee had a public repository with the domain in its content.

The current files did not look sensitive. The useful part was the commit history. An older commit included a file that had been updated later.

I opened the file history and checked the earlier version. It contained a GitHub token.

## Using the token

The CRM had a GitHub Enterprise instance at:

```text
https://github.enterprise.bugbountymasterclass.com/
```

I used the leaked token to authenticate to that instance. It worked, which gave access to the internal repositories and the flag.

## Why this works

Secrets committed to GitHub stay in git history even after the file is edited. Deleting the file in a later commit does not remove the old commit.

The token belonged to a user with access to the internal GitHub instance. A leaked token is a credential like any other.

## What I take from it

- Search GitHub for the target domain, company name and internal hostnames.
- Check the commit history and past versions of files, not only the current state. Tools like `gitleaks` and GitHub's own secret scanning exist for a reason.
- A token found in a personal repo can be valid on the company's self-hosted GitHub or API.
- The fix is revoking the token and preventing secrets from reaching repositories in the first place.

## What I'd do differently next time

I would check the token's permissions before using it, so I know what it can access and whether the impact goes beyond one repository.
