---
title: "oreAPI: BOLA and BOPLA Notes"
subtitle: "API security · Authorization notes"
date: 2026-12-17T12:00:00+01:00
description: "Short notes on the difference between authentication and authorization, and why BOLA and BOPLA are two separate problems in APIs."
tags: ["api", "bola", "bopla", "notes"]
aliases: ["/posts/oreapi-bola-bopla-notes/"]
draft: false
---
|  |  |
| --- | --- |
| **Source** | oreAPI module 1 notes |
| **Topic** | API authorization |
| **Type** | Study notes |

## Authentication vs authorization

Authentication answers "who is making this request?"

Authorization answers "are they allowed to do this?"

Most API bugs I see in notes and reports are not authentication bugs. The user is properly logged in. The problem is that the API never checks whether that user should be able to touch the object or field they are asking for.

## BOLA

BOLA is Broken Object Level Authorization. The API accepts an object identifier and returns or modifies the object without checking ownership.

Classic example:

```http
GET /api/v1/orders/1042 HTTP/1.1
Authorization: Bearer <user-token>
```

If the token belongs to user A, and order `1042` belongs to user B, the API should return `403`. If it returns the order, that is BOLA.

This is the API version of IDOR. The ID can be numeric, a UUID or an email. The test is the same: find an object ID, use your own session, and try to access another user's object.

## BOPLA

BOPLA is Broken Object Property Level Authorization. The object is yours, but the API lets you read or change properties you should not control.

Two common forms:

- **Excessive data exposure:** the API returns more fields than the UI shows, such as internal notes, role flags or other users' data.
- **Mass assignment:** the API accepts extra fields in the request body and saves them, such as `"role": "admin"` or `"is_verified": true`.

BOLA is about which object you can reach. BOPLA is about which properties of that object you can read or write.

## How I test for both

1. Log in as two different users. Save both tokens.
2. Map the endpoints that take an ID. Try user A's token with user B's object ID.
3. Inspect response JSON for fields the UI does not show.
4. Send extra fields in update requests and check whether they are stored.
5. Test both read and write operations. A GET can be protected while a PATCH is not.

## What I take from it

Object-level authorization and property-level authorization need separate tests. Finding one does not mean you checked the other. The fix is server-side checks on every request for both the object owner and the allowed fields.

Source: oreAPI module 1 — BOLA and BOPLA
