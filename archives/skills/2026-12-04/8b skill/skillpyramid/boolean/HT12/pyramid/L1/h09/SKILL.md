---
name: HT-ht12-h09
description: |
  Selects Hechuan Hotel when condition a is met, using shared condition priority enforcement
---

# Hotel Selection for Condition a

## Purpose
Selects Hechuan Hotel when condition a (meeting before 09:00 on check-in day after) is the first true condition in the evaluation sequence

## When to Use
When trip itinerary meets condition a and no higher-priority conditions are true

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting time
- Condition evaluation results from shared skill

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions need prioritized checking | provides: ordered condition results]
2. If condition a is the first true condition, select Hechuan Hotel
3. If no conditions are met, use default hotel selection

## Verification
Confirm Hechuan Hotel is selected only when condition a is the first true condition

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Requires prior condition evaluation via shared skill
- Does not handle other hotel mappings

## Output
Hotel selection result (Hechuan Hotel when condition a is met)
