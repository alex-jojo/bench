---
name: ht-ht09-h19
description: |
  Selects Yunbo Hotel when condition `c` (three consecutive nights) is true, leveraging shared condition evaluation logic.
---

# Hotel Selection for Three-Night Stays

## Purpose
Selects **Yunbo Hotel** when the booking covers at least three consecutive nights, leveraging shared condition evaluation logic.

## When to Use
When the trip includes three consecutive nights (`c = true`), overriding other conditions.

## Inputs / Expected Context
- Conditions `a`, `b`, and `c` (boolean flags)
- Shared condition-to-hotel mapping logic

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: `c = true` | provides: hotel selection]
2. If condition `c` is true, select **Yunbo Hotel** as the default outcome.

## Verification
Confirm that **Yunbo Hotel** is selected when `c = true` and other conditions are false or irrelevant.

## Constraints / Guardrails
- Only applicable when `c = true`. Other conditions are evaluated via shared logic.
- Assumes shared skill handles `a` and `b` checks before `c`.

## Output
**Yunbo Hotel** when `c = true`; otherwise, relies on shared logic for other conditions.
