---
title: "Wiz Masterclass: Logistics Company Admin Panel Compromise"
subtitle: "Bug Bounty Masterclass · Case study 4 · Stored XSS"
date: 2026-12-14T12:00:00+01:00
description: "Customer support submissions were viewed by staff on the backend. Input that was stored and rendered in the admin panel was the way in."
tags: ["wiz", "bug-bounty", "case-study", "xss", "stored-xss"]
aliases: ["/posts/wiz-logistics-admin-panel-compromise/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | Wiz Bug Bounty Masterclass |
| **Challenge** | 4 — Logistics Company Admin Panel Compromise |
| **Category** | Stored XSS |
| **Skills** | Input analysis, stored XSS, admin panel access |

## Overview

A logistics platform with package tracking and support requests. The description says the customer data was not only stored; it was viewed somewhere else on the backend.

That is the setup for stored XSS.

## The support form

The customer-facing side had a support form. I submitted a request through the form and watched the request in Burp.

The submitted content was accepted and stored. The important question was who sees it afterwards.

The description says staff members review submissions on the backend. If the admin panel renders the submission without escaping it, a script in the request runs in the staff member's browser.

## Testing the input

I put a small HTML/JavaScript payload in the support request and submitted it. When the backend view loaded the submission, the payload was rendered in the admin context.

From there the challenge goal was to reach the admin panel and capture the flag. In my case the flag showed up while checking the request and the response flow after the submission.

## Why this works

The customer-facing form accepted HTML. The admin panel displayed the raw submission.

This is not an attack against the customer. It is an attack against the staff member who opens the ticket. If the admin session is accessible to JavaScript, the payload can use it to read the admin panel or perform actions as the admin.

## What I take from it

- When a feature stores user input and staff review it later, think stored XSS.
- Test every field in the form: subject, description, name, attachment names. Not only the body.
- A payload that fires in your own browser is only step one. The goal is to see where the data is rendered for someone with more access.
- The fix is context-aware output encoding in the admin panel.

## What I'd do differently next time

I would bring up my own listener and try to read the admin session cookie, rather than relying on the payload rendering in my view. That shows the full impact more clearly.
