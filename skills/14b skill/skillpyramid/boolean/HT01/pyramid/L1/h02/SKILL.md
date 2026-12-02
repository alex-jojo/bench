---
name: HT-ht01-h02
description: |
  **Skill for Instance H02:**
---

Selects a hotel based on default logic when all conditions are false, avoiding Hechuan Hotel.

# Hotel Selection for Instance H02

## Purpose
Determine the correct hotel when all six conditions (a–f) are false, ensuring Hechuan Hotel is excluded.

## When to Use
When all six facts (a–f) are false, and the default hotel selection rule applies.

## Inputs / Expected Context
- A business trip itinerary with all six facts (a–f) explicitly defined as false
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse reference to `evaluate-conditions-for-hotel-selection` for condition evaluation

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. If the evaluation returns no true condition (all facts are false), apply the default hotel selection rule.
3. Exclude **Hechuan Hotel** as it is invalid in this scenario.
4. Select the default hotel from the remaining options (Songting, Yunbo, Qinglan).

## Verification
- Confirm all six facts (a–f) are explicitly false
- Validate that Hechuan Hotel is excluded from the default selection
- Ensure the default hotel is chosen from the remaining three options

## Constraints / Guardrails
- Only applies when all six facts are false
- Does not handle hotel mappings directly, only excludes Hechuan Hotel
- Default hotel selection logic remains unspecified beyond exclusion of Hechuan

## Output
A hotel label from Songting, Yunbo, or Qinglan (excluding Hechuan Hotel) based on default logic
