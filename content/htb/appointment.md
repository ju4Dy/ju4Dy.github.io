---
title: "HTB: Appointment"
subtitle: "Linux · Very easy"
date: 2026-12-07T09:00:00+01:00
description: "A login form with a SQL injection in the username field. A classic first web box."
tags: ["htb", "linux", "web", "sqli"]
aliases: ["/posts/htb-appointment/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | Hack The Box |
| **Difficulty** | Very easy |
| **Operating system** | Linux |
| **Skills** | Web enumeration, SQL injection, authentication bypass |

## Overview

Appointment is one of the first HTB web boxes. It is a web application with a login page and a SQL injection in the login form.

## Enumeration

I started with a service scan:

```bash
nmap -sVC <target>
```

Port 80 was open. The web page had a login form. There was nothing else interesting in the initial page source.

## Bypassing the login

The username and password were sent in a POST request. I tested the username field with a basic SQL injection payload:

```text
' OR 1=1 -- -
```

With a payload like this, the query returns a true condition and the login check passes without a valid password. The exact spacing and comment style can vary depending on the query, so it is worth trying a few versions.

I logged in and the flag was on the dashboard.

## Why this works

The application builds the login query by concatenating user input. The username field was not parameterised, so input like `' OR 1=1` changed the logic of the query.

Authentication bypass via SQL injection is one of the oldest web bugs. It still appears in labs and in older applications.

## What I take from it

- Always test login forms for SQL injection, even on a simple box.
- Try the username field first. Some apps only parameterise the password.
- Use a proxy or Repeater so you can see the exact request and adjust the payload.
- The fix is parameterised queries, not escaping quotes by hand.

## What I'd do differently next time

I would run `sqlmap` against the saved login request after the manual bypass to confirm the injection point. It makes the finding easier to explain.

Machine: [HTB — Appointment](https://app.hackthebox.com/machines/Appointment)
