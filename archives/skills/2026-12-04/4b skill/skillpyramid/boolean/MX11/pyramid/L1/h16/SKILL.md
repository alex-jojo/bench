---
name: MX-mx11-h16
description: |
  Determines email priority based on service failure, customer impact, workaround availability, and deadline, with executive urgency override
---

# MX-mx11-h16 Email Priority Determination

## Purpose
Assess email priority based on service failure, customer impact, workaround availability, and deadline, with executive urgency override

## When to Use
- Service failure (a: true)
- Customer impact (b: true)
- Workaround available (c: true)
- Deadline stated (d: true)
- Executive sender (e: true)
- Urgent request (f: true)

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. Check if a is true. If yes, set priority to P0.
2. Else, check if b is true. If yes, set priority to P1.
3. Else, check if c is true. If yes, set priority to P2.
4. Else, check if d is true. If yes, set priority to P0.
5. Else, [reuse skill: executive-urgent-priority-override | when: e and f are true and a, b, c, d are false | provides: P2].
6. Else, set priority to P3.

## Verification
- Confirm a, b, c, d, e, f values
- Validate priority assignments based on conditions
- Ensure reuse reference is correctly applied when e and f are true with no other conditions

## Constraints / Guardrails
- Only applies when a, b, c, d are all false and e and f are true
- Preserves original priority rules for other scenarios
- Does not override other priority conditions

## Output
P0 (highest urgency), P1 (medium urgency), P2 (lower urgency), or P3 (lowest urgency) based on conditions
