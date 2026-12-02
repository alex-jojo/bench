---
name: MX-mx11-h09
description: |
  Determines email priority based on conditions, with override for executive urgency when standard conditions are not met.
---

# MX-mx11-h09

## Purpose
Determine email priority based on conditions, with override for executive urgency when standard conditions are not met.

## When to Use
- Urgent action requested (f: true)
- Executive sender (e: true)
- Deadline (d: true)
- Service failure (a: true)
- Customer impact (b: true)
- Workaround (c: true)

## Inputs / Expected Context
- e: boolean (sender is executive)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e: true and f: true and a: false and b: false and c: false and d: false | provides: P2 priority]
2. If condition 1 is met, set priority to P2
3. Else, check if f is true → set priority to P2
4. Else, check if e is true → set priority to P2
5. Else, check if d is true → set priority to P2
6. Else, set priority to P3 (default)

## Verification
- Confirm e and f are true with a, b, c, d false → priority P2
- Validate f is true → priority P2
- Ensure e is true → priority P2
- Check d is true → priority P2
- Default to P3 when no conditions apply

## Constraints / Guardrails
- Only applies when a, b, c, d are false for executive-urgent-priority-override
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P2 (medium urgency) when urgent request (f) or executive (e) or deadline (d) applies; P3 otherwise
