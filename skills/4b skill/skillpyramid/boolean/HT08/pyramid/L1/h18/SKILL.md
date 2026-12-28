---
name: HT-ht08-h18
description: |
  Delegates hotel selection to a reusable condition-priority skill for accurate evaluation based on business trip criteria.
---

# Hotel Selection with Condition Priority

## Purpose
Delegate hotel selection to a reusable condition-priority skill that evaluates business trip criteria in order.

## When to Use
- When determining hotel selection based on business trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection | provides: select hotel based on first true condition (a, b, c) or default (d)]
1. The condition-priority skill evaluates conditions in order: a → b → c → d
2. The shared skill handles prioritization and selection logic as defined in its workflow

## Verification
- Confirm the condition-priority skill evaluates conditions in order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c) or default (d)
