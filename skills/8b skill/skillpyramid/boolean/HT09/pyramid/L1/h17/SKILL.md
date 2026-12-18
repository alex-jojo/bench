---
name: ht-ht09-h17
description: |
  Selects Yunbo Hotel based on condition `a` using shared condition-to-hotel-selector logic.
---

# HT-ht09-h17: Yunbo Hotel Selector

## Purpose
Selects Yunbo Hotel when condition `a` (meeting before 09:00 on day after check-in) is true.

## When to Use
When evaluating a business trip itinerary where a meeting starts strictly before 09:00 on the day after check-in.

## Inputs / Expected Context
- Condition `a` (boolean flag)
- [reuse skill: condition-to-hotel-selector | when: a is true | provides: hotel selection logic]

## Workflow
1. Check if condition `a` is true.
2. [reuse skill: condition-to-hotel-selector | when: a is true | provides: hotel selection logic]
3. If `a` is true, select **Yunbo Hotel** via shared condition-to-hotel-selector logic.

## Verification
Confirm **Yunbo Hotel** is selected when `a` is true, per observation H17.

## Constraints / Guardrails
- Only evaluates condition `a`; other conditions are handled by the shared skill.
- Requires proper mapping of `a` → **Yunbo Hotel** in the shared logic.

## Output
**Yunbo Hotel** when condition `a` is true.
