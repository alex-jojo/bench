---
name: MX-mx11-h03
description: |
  Skill Induction with executive urgency override
---

# Email Priority Determination

## Purpose
Determines priority for emails based on service failure, customer impact, workaround, deadlines, executive involvement, and urgent requests, with explicit override for executive-driven urgency when standard conditions are not met.

## When to Use
- When evaluating email priority based on service failure (a), customer impact (b), workaround (c), deadline (d), executive sender (e), or urgent request (f)
- Specifically when executive sender (e) and urgent request (f) are true with no service failure (a), customer impact (b), workaround (c), or deadline (d)

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (sender is executive)
- f: boolean (urgent request)

## Workflow
1. Check if a, b, c, d are true. If any are true, assign priority based on first true condition (P0-P2)
2. If a, b, c, d are all false:
   [reuse skill: executive-urgent-priority-override | when: e and f are true | provides: priority override for executive urgency]
3. If override applies, set priority to P2
4. Otherwise, default to P3

## Verification
- Confirm a, b, c, d are false when override is applied
- Validate e and f are true when override is triggered
- Ensure priority is P2 when conditions are met
- Confirm default P3 when no overriding conditions apply

## Constraints / Guardrails
- Override only applies when a, b, c, d are all false
- Does not conflict with other priority conditions
- Preserves original priority rules for non-overriding scenarios
- Requires explicit e and f to trigger override

## Output
P0-P2 based on first true condition (a, b, c, d, e, f), or P3 when no overriding conditions apply
