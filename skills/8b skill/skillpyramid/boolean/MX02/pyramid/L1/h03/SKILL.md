---
name: mx-mx02-h03
description: |
  Determines priority when sender is an executive (e) and no other conditions (a, b, c, d, f) apply.
---

# Priority Determinant (Executive Only)

## Purpose
Evaluates email priority when the sender is an executive (e) and no other conditions (a, b, c, d, f) are met, defaulting to P1.

## When to Use
- Emails from executives (e)
- When no service failure (a), customer impact (b), workaround (c), deadline (d), or urgency (f) is present

## Inputs / Expected Context
- Sender's executive status (e)
- Absence of other conditions (a, b, c, d, f)

## Workflow
[reuse skill: priority-determinant-e-d | when: sender is executive (e) and no other conditions (a, b, c, d, f) apply | provides: priority based on executive status]

## Verification
- Confirm priority is P1 when executive sender (e) is present and no other conditions apply
- Validate that other conditions (a, b, c, d, f) are explicitly absent

## Constraints / Guardrails
- Only applies when no other conditions (a, b, c, d, f) are present
- Assumes priority-determinant-e-d handles all executive-related priority logic
- Does not override priority-determinant-e-d's evaluation order

## Output
- Priority level (P1) when executive sender (e) is present and no other conditions (a, b, c, d, f) apply
