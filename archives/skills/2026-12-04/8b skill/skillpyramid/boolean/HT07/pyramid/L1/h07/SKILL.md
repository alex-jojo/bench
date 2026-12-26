---
name: ht-ht07-h07
description: |
  Selects Yunbo Hotel when condition c (three consecutive nights) is the first true condition in the standardized evaluation sequence.
---

# HT-ht07-h07

## Purpose
Selects Yunbo Hotel when condition c (booking covers at least three consecutive nights) is the first true condition in the standardized evaluation sequence.

## When to Use
When evaluating hotel selection for a trip where the booking covers at least three consecutive nights, and no higher-priority conditions (a, b, d, e, f) are met.

## Inputs / Expected Context
- Condition c: Booking covers at least three consecutive nights
- Condition evaluation results from the shared process

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions are evaluated | provides: hotel selection based on first true condition]
2. If condition c is the first true condition, select **Yunbo Hotel**.

## Verification
Confirm that **Yunbo Hotel** is selected only when condition c is true and no higher-priority conditions are met.

## Constraints / Guardrails
- Only applies when condition c is the first true condition in the evaluation sequence.
- Relies on the shared condition-evaluation-process for ordered condition checking.

## Output
**Yunbo Hotel**
