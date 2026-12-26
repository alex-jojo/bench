---
name: MX-mx11-h11
description: |
  Determines email priority based on service failure, deadline, urgent request, and executive sender, with reuse of executive urgency override mechanism.
---

# MX-mx11-h11: Email Priority Determination

## Purpose
Assigns priority to emails based on service failure, deadline, urgent request, and executive sender, leveraging a reusable override mechanism for executive-driven urgency when standard conditions are not met.

## When to Use
- Email reports service failure (a)
- Email includes deadline (d)
- Email contains explicit urgent request (f)
- Sender is executive (e)
- Conditions a, b, c, d are not met

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (sender is executive)
- f: boolean (urgent request)

## Workflow
1. Check if a is true → set priority to P0
2. Else if d is true → set priority to P1
3. Else if f is true → set priority to P0
4. Else [reuse skill: executive-urgent-priority-override | when: e and f and a false and b false and c false and d false | provides: priority P2]
5. Else → set priority to P3

## Verification
- Confirm a, d, f, e, and other conditions are evaluated in order
- Validate reuse reference is triggered only when e and f are true with a, b, c, d false
- Ensure priority is correctly set to P2 in override scenario
- Verify override does not interfere with other priority conditions

## Constraints / Guardrails
- Override only applies when a, b, c, d are false
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
Priority level (P0, P1, P2, or P3) based on email content and sender role
