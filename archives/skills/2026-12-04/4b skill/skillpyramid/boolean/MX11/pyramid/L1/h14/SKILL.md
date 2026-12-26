---
name: MX-mx11-h14
description: |
  Determines email priority based on service failure, customer impact, and executive urgency conditions.
---

# Email Priority Determination

## Purpose
Assigns priority to emails based on service failure, customer impact, and executive urgency conditions.

## When to Use
- Service failure (a) is true
- Customer impact (b) is true
- Workaround (c) is false
- Deadline (d) is false
- Executive sender (e) is true
- Urgent request (f) is true

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. Check if a is true → set priority to P0
2. If a is false, check if b is true → set priority to P1
3. If a and b are false, check if c is false → set priority to P2
4. If a, b, c are false, check if d is true → set priority to P0
5. If a, b, c, d are false, check if e and f are true → [reuse skill: executive-urgent-priority-override | when: e and f are true and a, b, c, d are false | provides: priority override]
6. If none of the above, set priority to P3

## Verification
- Confirm a, b, c, d, e, f values
- Validate priority assignments against organizational policy
- Ensure reuse reference correctly applies when e and f are true with a, b, c, d false

## Constraints / Guardrails
- Only applies when a, b, c, d are false and e/f are true
- Preserves original priority rules for other scenarios
- Does not override other priority conditions

## Output
P0 (highest urgency) if service failure (a) is true
P1 (medium urgency) if customer impact (b) is true
P2 (lower urgency) if no service failure, no customer impact, and no workaround
P0 (highest urgency) if deadline (d) is true
P3 (lowest urgency) if no conditions apply
