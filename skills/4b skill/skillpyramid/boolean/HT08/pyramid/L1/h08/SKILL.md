---
name: HT-ht08-h08
description: |
  Select contract hotel based on condition priority evaluation using shared logic
---

# Hotel Contract Selection

## Purpose
Select the appropriate contract hotel using a shared condition-priority evaluation system

## When to Use
- When determining hotel contracts based on business trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
1. [reuse skill: hotel-selection-condition-priority | when: condition a is true | provides: hotel selection]
2. [reuse skill: hotel-selection-condition-priority | when: condition b is true | provides: hotel selection]
3. [reuse skill: hotel-selection-condition-priority | when: condition c is true | provides: hotel selection]
4. [reuse skill: hotel-selection-condition-priority | when: condition d is true | provides: hotel selection]
5. [reuse skill: hotel-selection-condition-priority | when: none of the above | provides: default hotel selection]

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
