---
name: MX-mx11-h12
description: |
  Determines email priority based on service failure, customer impact, workaround, deadline, and executive urgency conditions
---

# MX-mx11-h12: Email Priority Determination

## Purpose
Assigns priority to emails based on service failure, customer impact, workaround, deadline, and executive urgency conditions

## When to Use
- Email reports service failure (a)
- Customer's business is affected (b)
- No workaround available (c)
- Deadline for completion (d)
- Sender is executive (e)
- Explicit urgent request (f)

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (sender is executive)
- f: boolean (urgent request)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e: true and f: true and a: false and b: false and c: false and d: false | provides: priority override]
2. Check if a is true → P0
3. Else check if b is true → P0
4. Else check if c is true → P2
5. Else check if d is true → P0
6. Else default to P3

## Verification
- Confirm e and f are true with a, b, c, d all false
- Validate priority is P2 when conditions are met
- Ensure original priority rules apply when override conditions are not met

## Constraints / Guardrails
- Only applies when a, b, c, d are all false
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P0 (highest urgency), P2 (medium urgency), or P3 (lowest urgency) based on conditions
