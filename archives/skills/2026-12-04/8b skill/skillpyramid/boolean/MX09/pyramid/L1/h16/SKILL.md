---
name: mx-mx09-h16
description: |
  Assigns priority P3 when customer business is blocked (b = true) but a workaround exists (c = false), with no deadline/urgent request.
---

# MX-mx09-h16 Priority Assignment

## Purpose
Assigns priority P3 when a customer's business is blocked without a workaround, and no urgent request or deadline is present.

## When to Use
- When evaluating emails where b = true, c = false, d = false, e = false, f = false
- As a fallback when general priority rules do not apply

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: email priority conditions are present | provides: structured evaluation of a-f]
2. If b = true, c = false, d = false, e = false, f = false → Assign **P3**
3. Otherwise, use output from priority-assignment-conditions

## Verification
- Confirm b = true, c = false, d = false, e = false, f = false for P3
- Validate that general priority rules apply when conditions differ

## Constraints / Guardrails
- **Special Case**: Explicitly defaults to P3 for blocked customer with workaround
- **Dependent Logic**: Requires priority-assignment-conditions for broader condition coverage

## Output
- **P3** when b = true, c = false, d = false, e = false, f = false
- Output from priority-assignment-conditions for other scenarios
