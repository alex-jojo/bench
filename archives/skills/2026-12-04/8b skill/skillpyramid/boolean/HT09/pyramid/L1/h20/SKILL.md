---
name: ht-ht09-h20
description: |
  Selects Hechuan Hotel when all conditions a, b, and c fail, using standardized condition evaluation logic
---

# Hotel Selection - Default Case

## Purpose
Selects Hechuan Hotel when all three conditions (a, b, c) are false by reusing standardized condition evaluation logic.

## When to Use
- All three conditions (a, b, c) are false
- Default hotel selection is required for the specific condition set

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option (Hechuan Hotel)

## Workflow
[reuse skill: condition-evaluation-order | when: conditions a/b/c are evaluated | provides: ordered condition checking]
If all conditions are false, select **Hechuan Hotel** as the default option.

## Verification
- Confirm condition evaluation order (a → b → c) is followed via shared logic
- Validate default logic applies only when all conditions fail
- Ensure Hechuan Hotel is selected for the specific condition set

## Constraints / Guardrails
- Must be used with the standardized condition evaluation order
- Default logic must explicitly specify Hechuan Hotel
- Evaluation order cannot be modified without revalidation

## Output
- **Hechuan Hotel** when conditions a, b, and c are all false
