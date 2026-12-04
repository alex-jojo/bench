---
name: HT-ht09-h16
description: |
  **Skill Induction with Reused Evaluation Logic**
---

# Skill Induction with Reused Evaluation Logic

## Purpose
Determine the correct hotel for a business trip scenario where conditions a (early meeting) and c (3-night booking) are true, using a shared evaluation mechanism.

## When to Use
When evaluating a business trip scenario where the lead guest's first meeting starts before 09:00 and the booking covers 3 consecutive nights, requiring hotel selection based on condition evaluation.

## Inputs / Expected Context
- Business trip itinerary with conditions a (true) and c (true)
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Predefined condition-hotel mappings for this specific scenario

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: conditions a and c are true | provides: hotel selection based on condition evaluation]
2. Confirm that the first true condition in the evaluation sequence (a → b → c → d → e → f) is condition a (meeting before 09:00) and condition c (3-night booking).
3. Verify that the hotel selected by the reused evaluation logic is not Songting Hotel, as confirmed by feedback ruling it out in this scenario.
4. Ensure the evaluation process respects the ordered condition checks and applies the correct hotel mapping for this instance.

## Verification
- Confirm the reused evaluation logic correctly identifies condition a as the first true condition.
- Validate that the selected hotel matches the expected outcome (not Songting Hotel) for this specific scenario.
- Ensure no other conditions override the evaluation sequence.

## Constraints / Guardrails
- Condition evaluation order must follow the predefined sequence (a → b → c → d → e → f).
- This skill's specific condition-hotel mappings must align with the feedback ruling out Songting Hotel when a and c are true.
- The default hotel is only used if all conditions are false, which is not the case here.

## Output
The hotel selected by the shared evaluation logic, which must not be Songting Hotel when conditions a and c are true.
