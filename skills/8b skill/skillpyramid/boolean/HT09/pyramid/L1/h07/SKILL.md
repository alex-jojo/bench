---
name: ht-ht09-h07
description: |
  Selects Yunbo Hotel when condition a is true by reusing the sequential condition evaluation logic.
---

# HT-ht09-h07: Condition a → Yunbo Hotel Selector

## Purpose
Selects **Yunbo Hotel** when condition **a** (meeting starts strictly before 09:00 on the day after check-in) is true.

## When to Use
When evaluating hotel selection for trips where condition **a** is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Conditions **a**, **b**, **c** (boolean flags)
- Reuse of `condition-to-hotel-selector` for sequential condition evaluation

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: a is true | provides: sequential condition check]
2. If condition **a** is true, select **Yunbo Hotel** as the result.

## Verification
Confirm **Yunbo Hotel** is selected when **a** is true, and the broader logic handles other conditions when **a** is false.

## Constraints / Guardrails
- Only applies when **a** is the first true condition in the evaluation sequence.
- Requires pairing with `condition-to-hotel-selector` for full condition coverage.

## Output
**Yunbo Hotel** if condition **a** is true; otherwise, result from broader condition evaluation.
