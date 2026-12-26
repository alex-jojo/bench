---
name: HT-ht06-h05
description: |
  **Skill for Instance H05 with default fallback**
---

# Hotel Selection for Instance H05

## Purpose
Select Yunbo Hotel if condition a is true; otherwise, fall back to Qinglan Hotel when no other conditions apply

## When to Use
When evaluating hotel selection for Instance H05 based on meeting time after check-in and other conditions

## Inputs / Expected Context
- Evaluation of condition a (meeting starts strictly before 09:00)
- Evaluation of other conditions (d, e) if applicable
- Determination that no conditions are met

## Workflow
1. Check if condition a is true (meeting starts strictly before 09:00). If true, select **Yunbo Hotel**.
2. If condition a is false, evaluate other conditions (d, e) if applicable.
3. If none of the conditions are true, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: fallback to Qinglan Hotel]

## Verification
- Confirm condition a was evaluated and found false
- Ensure other conditions (d, e) were checked if applicable
- Validate that the fallback mechanism was triggered when no conditions were met

## Constraints / Guardrails
- Only applicable to Instance H05
- Cannot override explicit condition matches
- Fallback only occurs after all conditions are explicitly evaluated as false

## Output
Yunbo Hotel (if condition a is true) or Qinglan Hotel (if all conditions are false)
