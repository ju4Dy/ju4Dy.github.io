---
title: "TryHackMe: The Hacker Methodology"
subtitle: "TryHackMe · Pentest process notes"
date: 2026-12-06T12:00:00+01:00
description: "My notes from the Hacker Methodology room: the six steps of a pentest and the tools I use at each stage."
tags: ["thm", "tryhackme", "methodology", "notes"]
aliases: ["/posts/tryhackme-hacker-methodology/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | TryHackMe |
| **Type** | Room notes |
| **Topics** | Pentest process, recon, enumeration, reporting |

## The six steps

The room describes the process pentesters follow as six stages:

1. Reconnaissance
2. Enumeration / Scanning
3. Gaining Access
4. Privilege Escalation
5. Covering Tracks
6. Reporting

The stages are not always linear. You go back to enumeration after every new piece of information.

## 1. Reconnaissance

This is gathering information before touching the target too hard. The room lists tools such as:

- Google dorking
- Wikipedia and company sites
- who.is
- sublist3r
- hunter.io
- builtwith.com
- Wappalyzer

On a real assessment I use the same idea: subdomains, DNS, email patterns, technology stack, leaked files and public documents.

## 2. Enumeration and scanning

This is where you map the target:

- Ports and services with `nmap`.
- Web directories and files.
- Users, shares and versions.
- Parameters and hidden endpoints.

The room keeps it simple, but this is usually the longest stage on a real target.

## 3. Gaining access

This is the exploitation step. Every service you found in enumeration is a possible way in. Web bugs, weak credentials, default logins and public exploits all belong here.

## 4. Privilege escalation

On Linux, one of the first commands I run is the SUID search:

```bash
find / -perm -4000 -type f 2>/dev/null
```

Other things I check:

- `sudo -l`
- cron jobs
- writable files and services
- kernel version
- credentials left in home directories and config files

On Windows the equivalent checks include local groups, services, scheduled tasks and stored credentials.

## 5. Covering tracks

In a lab this usually means cleaning up shells, files and accounts you created. In a real engagement, you follow the rules of engagement and keep a clear log of what you did.

I do not delete logs or hide activity on a client engagement. That is not what a pentester should do. I clean up the artifacts I created and hand over the evidence.

## 6. Reporting

The report is the deliverable. A finding without clear steps, evidence and impact does not help the client fix anything.

## How I use this

I keep this process as a checklist, not a script. When I get stuck, I go back a step: re-enumerate, check the service version again, or look at the response I skipped earlier.

Room: [TryHackMe — The Hacker Methodology](https://tryhackme.com/)
