---
name: HT-ht12-h19
description: |
  **Skill Induction for Instance H19 with Shared Evaluation**
---

# Evaluate Conditions for H19 with Shared Logic

## Purpose
Select the correct hotel for instance H19 by using the shared evaluation mechanism to determine the first applicable condition.

## When to Use
When processing a business trip itinerary for instance H19, specifically when the stay includes three consecutive nights (condition c) or requires fallback evaluation of other conditions.

## Inputs / Expected Context
- A business trip itinerary with observations about:
  - Meeting times after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
2. If the shared evaluation mechanism identifies a true condition, select the corresponding hotel.
3. If all conditions are false, use the default hotel (Qinglan Hotel).

## Verification
- Confirm that the shared evaluation mechanism correctly identifies the first applicable condition.
- Ensure the shared evaluation mechanism is used for all conditions in the correct order.
- Validate that the default hotel is used only when no conditions are met.

## Constraints / Guardrails
- The evaluation order is strictly enforced (a → b → c → d → e → f).
- The default hotel (Qinglan Hotel) is used only when no conditions are met.

## Output
The selected hotel name (Songting, Yunbo, Hechuan, or Qinglan) based on the first true condition in the evaluation sequence.
