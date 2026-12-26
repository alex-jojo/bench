---
name: ht-ht07-h15
description: |
  Maps condition c (3 consecutive nights) to Yunbo Hotel via the condition evaluation process.
---

# ht-ht07-h15: Condition c Mapping to Yunbo Hotel

## Purpose
Selects **Yunbo Hotel** when condition **c** (booking covers at least three consecutive nights) is true, using the standardized condition evaluation process.

## When to Use
When evaluating hotel selection for trips with at least three consecutive nights, and no higher-priority conditions (a, b) are met.

## Inputs / Expected Context
- Condition c: Booking covers at least three consecutive nights
- Reuse of condition-evaluation-process for structured condition checking

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition c is true | provides: hotel selection]
2. If condition c is true, the process maps this to **Yunbo Hotel** (H15).

## Verification
Confirm the selected hotel is **Yunbo Hotel** when condition c is true and no higher-priority conditions apply.

## Constraints / Guardrails
- Only applicable when condition c is true and no higher-priority conditions (a, b) are met.
- Relies on the condition-evaluation-process for structured condition checking.

## Output
Yunbo Hotel
