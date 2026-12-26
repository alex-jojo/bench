---
name: HT-ht08-h11
description: |
  **Provisional Skill for Instance H11 with Condition A Check**
---

# Provisional Skill for Instance H11 with Condition A Check

## Purpose
Select Hechuan Hotel when the lead guest's final intercity leg is a train and the stay includes at least three consecutive nights, after evaluating condition a first.

## When to Use
When processing hotel selection for H11, this skill must first evaluate condition a (meeting starts strictly before 09:00 on the morning after check-in) before assessing other conditions.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- Lead guest's final intercity leg (mode of transport)
- Stay duration (number of consecutive nights)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: assessing hotel selection | provides: boolean result for condition a]
2. If condition a is true, proceed with hotel selection based on a's result (untested in this skill)
3. If condition a is false, check if the lead guest's final intercity leg is a **train** (b = true) AND the stay includes **at least three consecutive nights** (c = true)
4. If both b and c are true, select **Hechuan Hotel**
5. If conditions are not met, evaluate subsequent conditions (untested in this skill)

## Verification
- Confirm condition a is evaluated first using local time at the destination
- Validate b and c against the provided travel data
- Ensure Hechuan Hotel is selected only when b AND c are true

## Constraints / Guardrails
- Condition a must be evaluated before any other conditions
- This skill only implements the b AND c condition for Hechuan Hotel
- The exact hotel mapping for condition a remains untested

## Output
Hotel selection decision based on condition a evaluation and b AND c criteria
