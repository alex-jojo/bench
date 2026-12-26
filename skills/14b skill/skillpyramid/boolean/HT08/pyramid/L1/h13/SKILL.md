---
name: HT-ht08-h13
description: |
  Select Hechuan Hotel if the lead guest's final intercity leg is a train (condition b)
---

# HT-ht08-h13

## Purpose
Select Hechuan Hotel when the lead guest's final intercity leg is a train (condition b), after evaluating condition a first.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) and condition a is false.

## Inputs / Expected Context
- Lead guest's final intercity leg details
- Meeting start time (local to destination)
- Scheduled check-in date

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: assessing hotel selection | provides: condition a evaluation]
2. If condition a is true, skip this skill and proceed to the hotel mapped to condition a.
3. If condition a is false, check if the lead guest's final intercity leg is a train (condition b).
4. If condition b is true, select **Hechuan Hotel**.
5. If condition b is false, evaluate subsequent conditions (c, d, e, f) in order or use the default.

## Verification
- Confirm condition a was evaluated first using the shared skill.
- Validate that Hechuan Hotel is selected only when condition b is true and condition a is false.

## Constraints / Guardrails
- This skill only applies when condition a is false.
- Condition b must be explicitly evaluated as a train (not bus, flight, or car).
- The check for condition b must occur after the shared condition a evaluation.

## Output
Hotel selection of **Hechuan Hotel** if condition b is true and condition a is false.
