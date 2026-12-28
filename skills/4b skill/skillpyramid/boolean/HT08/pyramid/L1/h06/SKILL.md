---
name: HT-ht08-h06
description: |
  Select hotel based on condition priority and first true condition evaluation using a shared hotel selection mechanism.
---

# Hotel Selection Based on Condition Priority

## Purpose
Select the appropriate hotel based on condition priority and first true condition evaluation using a shared hotel selection mechanism.

## When to Use
- When evaluating hotel selection based on business trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: conditions a, b, c, d, e, f are evaluated | provides: hotel selection based on first true condition]
1. Delegate condition evaluation to the shared hotel selection mechanism
2. The appropriate hotel is selected based on the first true condition

## Verification
- Confirm the first true condition in the evaluation order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c, d) or default (Qinglan Hotel)
