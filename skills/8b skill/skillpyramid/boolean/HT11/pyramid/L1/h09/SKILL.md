---
name: HT-ht11-h09
description: |
  Selects Yunbo Hotel when condition `a` (early morning meeting) is the first true condition in the evaluation sequence
---

# Hotel Selection for Early Morning Meetings

## Purpose
Selects **Yunbo Hotel** when a meeting starts strictly before 09:00 on the day after check-in, following the strict condition evaluation order.

## When to Use
When the first true condition in the evaluation sequence (`a` → `b` → `c`) is `a` (meeting before 09:00).

## Inputs / Expected Context
- Trip itinerary with conditions `a`, `b`, `c`, `d`, `e`, `f`
- Hotel selection criteria based on condition evaluation order

## Workflow
[reuse skill: condition-evaluation-order | when: evaluating hotel selection conditions | provides: prioritized condition checks]
1. Confirm condition `a` (meeting before 09:00) is the first true condition in the evaluation sequence
2. If `a` is true, select **Yunbo Hotel** as the contract hotel

## Verification
Validate that `a` is the first true condition and the selection aligns with the evaluation order.

## Constraints / Guardrails
- Only applies when `a` is the first true condition
- Does not override other conditions or evaluation order logic
- Assumes proper input context with valid condition values

## Output
**Yunbo Hotel** selected when `a` is the first true condition in the evaluation sequence
