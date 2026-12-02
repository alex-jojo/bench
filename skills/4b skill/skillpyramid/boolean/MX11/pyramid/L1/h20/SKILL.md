---
name: MX-mx11-h20
description: |
  Determines priority for emails with service failure (a) but no customer impact (b), workaround (c), or deadline (d), incorporating executive urgency override logic.
---

# MX-mx11-h20: Service Failure Priority with Executive Override

## Purpose
Assigns priority to emails reporting service failures when customer impact, workaround, or deadline are absent, with executive urgency overriding default rules.

## When to Use
- Service failure (a: true)
- No customer impact (b: false)
- Workaround available (c: false)
- No deadline (d: false)
- Executive sender (e: true) and urgent request (f: true)

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (sender is executive)
- f: boolean (urgent request)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e: true and f: true and a: false and b: false and c: false and d: false | provides: P2 override]
2. If step 1 applies, set priority to P2
3. Else, check a (service failure): set to P0
4. Else, check b (customer impact): set to P0
5. Else, check d (deadline): set to P0
6. Else, check c (workaround): set to P3
7. Else, default to P3

## Verification
- Confirm executive-urgent-priority-override conditions are met before applying P2
- Validate service failure (a) and absence of b/c/d before P0
- Ensure workaround (c) and absence of a/b/d before P3

## Constraints / Guardrails
- Override only applies when e: true, f: true, and a/b/c/d: false
- Default priority rules take precedence when override conditions are not met
- Preserves original priority logic for non-overriding cases

## Output
P2 (medium urgency) when executive sender (e) and urgent request (f) are true with no other conditions, otherwise P0 for service failures and P3 for workarounds
