---
name: HT-ht11-h01
description: |
  Selects Hechuan Hotel when condition `c` (three consecutive nights) is true
---

# HT-ht11-h01: Hechuan Hotel Selection Rule

## Purpose
Selects **Hechuan Hotel** when the booking covers at least three consecutive nights (`c` is true), following the shared condition evaluation order.

## When to Use
When evaluating hotel selection and condition `c` (three consecutive nights) is true, after verifying the prioritized condition order.

## Inputs / Expected Context
- Trip itinerary with conditions `a`, `b`, `c`, `d`, `e`, `f`
- Evidence that condition `c` is true and no higher-priority conditions (`a`, `b`) are true

## Workflow
1. [reuse skill: condition-evaluation-order | when: checking conditions | provides: a → b → c priority]
2. If condition `c` (three consecutive nights) is true, select **Hechuan Hotel**

## Verification
Confirm that the selection aligns with the first true condition in the evaluation sequence (here, `c`), and that no higher-priority conditions (`a`, `b`) override it.

## Constraints / Guardrails
- Only applies when `c` is true and no higher-priority conditions (`a`, `b`) are true
- Requires strict adherence to the shared condition evaluation order
- Does not apply if `c` is false or if other conditions (`a`, `b`, `d`, `e`, `f`) are true

## Output
**Hechuan Hotel** when condition `c` is the first true condition in the evaluation sequence
