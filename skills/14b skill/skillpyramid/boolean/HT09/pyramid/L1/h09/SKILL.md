---
name: HT-ht09-h09
description: |
  **Skill Induction:** Select Hechuan Hotel when lead guest arrives by train and checks in at or after 22:00
---

# Select Hechuan Hotel for Train Arrival After 22:00

## Purpose
Determine when to select Hechuan Hotel based on specific arrival conditions

## When to Use
When the lead guest arrives by train (b = true) and checks in at or after 22:00 (d = true)

## Inputs / Expected Context
- Business trip itinerary with evaluated conditions (a-f)
- [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection]

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection]
2. If the first true condition is (b AND d), select **Hechuan Hotel**
3. If conflicting conditions arise, prioritize the first true condition in the ordered set

## Verification
- Confirm that the evaluation order follows the task structure
- Verify that (b AND d) was the first true condition
- Ensure Hechuan Hotel is selected when conditions match

## Constraints / Guardrails
- Must follow the predefined condition evaluation order
- (b AND d) takes precedence over other combinations
- Only applies when all conditions (b, d, c, e, f) are true

## Output
**Hechuan Hotel** when conditions (b AND d) are true and are the first applicable condition
