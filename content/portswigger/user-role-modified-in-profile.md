---
title: "PortSwigger: User Role Can Be Modified in User Profile"
subtitle: "Web Security Academy · Access control"
date: 2026-11-26T12:00:00+01:00
description: "The profile update endpoint accepted a roleid field I added myself. A quick look at mass assignment and forgotten JSON fields."
tags: ["portswigger", "web", "access-control", "mass-assignment", "lab"]
aliases: ["/posts/portswigger-user-role-modified-in-profile/"]
draft: false
---
|  |  |
| --- | --- |
| **Platform** | PortSwigger Web Security Academy |
| **Topic** | Access control |
| **Difficulty** | Apprentice |
| **Skills** | Burp Repeater, JSON manipulation, mass assignment |

## Overview

This lab is about a field the application accepts but never shows you in the UI.

I logged in as a normal user and opened the account page. I changed my email address with Burp running so I could see the request. The update went out as JSON, roughly like this:

```http
POST /my-account/change-email HTTP/1.1
Content-Type: application/json

{"email":"user@example.com"}
```

## Adding the missing field

I sent the request to Repeater and added a `roleid` field to the JSON body:

```json
{
  "email": "user@example.com",
  "roleid": 2
}
```

I forwarded the request, then reloaded `/admin` in the browser. The admin panel opened. I deleted `carlos` and the lab was solved.

The important part is that the server did not reject the extra field. It took the value and updated the role.

## Why this works

The profile update endpoint accepted more fields than the form showed. The frontend only knew about `email`. The backend copied what it received into the user record, including `roleid`.

That is mass assignment, or over-posting. The developer expected the UI to send safe fields. The server did not enforce that expectation.

## What I take from it

- Whenever a request updates a profile, watch the JSON or form body. Try adding fields the UI does not show.
- Look for role-related names: `roleid`, `role`, `is_admin`, `admin`, `permissions`, `status`.
- Test both sides. A field might be ignored on one endpoint and accepted on another, such as `change-email` versus a full profile update.
- The fix is server-side allow-listing. Never bind request JSON directly to the user model.

## What I'd do differently next time

I would fetch my own profile after the update to confirm the value was actually stored before trying `/admin`. It keeps the test clean and tells you whether the problem is in the update or the authorization check.

Lab link: [User role can be modified in user profile](https://portswigger.net/web-security/access-control/lab-user-role-can-be-modified-in-user-profile)
