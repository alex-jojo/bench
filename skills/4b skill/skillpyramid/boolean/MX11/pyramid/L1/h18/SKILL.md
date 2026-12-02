---
name: MX-mx11-h18
description: |
  Email prioritization with executive urgency override for edge cases
---

# Email Priority Determination

## Purpose
Applies standard priority rules while delegating to executive-urgent-priority-override for edge cases involving executive senders and urgent requests when standard conditions are not met.

## When to Use
- Standard priority conditions (a, b, c, d) apply
- Executive sender (e) with urgent request (f) when no other conditions are met
- Edge case prioritization when standard rules conflict

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. Check if a, b, d are true (service failure, customer impact, deadline)
2. [reuse skill: executive-urgent-priority-override | when: e and f are true with a, b, c, d false | provides: priority override]
3. If conditions met, apply P0 priority
4. Otherwise, follow standard priority rules:
   a. If a is true → P0
   b. If b is true → P1
   c. If d is true → P0
   d. If e and f are true → P0
   e. Default → P3

## Verification
- Confirm a, b, d status
- Validate e and f conditions
- Check if executive-urgent-priority-override applies
- Ensure priority aligns with conditions

## Constraints / Guardrails
- Only delegates to executive-urgent-priority-override when a, b, c, d are false
- Preserves standard priority rules for most cases
- Does not override existing priority conditions

## Output
Priority level (P0, P1, P2, or P3) based on email content and sender role
