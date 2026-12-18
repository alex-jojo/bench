---
name: HT-ht11-h20
description: |
  Selects Hechuan Hotel when lead guest arrives via intercity train (condition `b = true`) after verifying the condition evaluation order
---

# Hechuan Hotel Selection Rule

## Purpose
Selects Hechuan Hotel when the lead guest arrives via intercity train (condition `b = true`) after verifying the condition evaluation order.

## When to Use
When the lead guest's intercity arrival is via train (condition `b = true`) and the evaluation order confirms this as the first true condition.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation order

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition checks | provides: a→b→c priority]
2. If condition `b` (train intercity arrival) is true, select **Hechuan Hotel**
3. If `b` is false, evaluate subsequent conditions in order

## Verification
Confirm Hechuan Hotel is selected only when `b = true` and no earlier conditions (a/c) are true.

## Constraints / Guardrails
- Only applies when `b = true` and evaluation order is enforced
- Does not override default selection if all conditions are false

## Output
**Hechuan Hotel** when lead guest arrives via intercity train (condition `b = true`)
