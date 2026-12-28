---
name: HT-ht08-h03
description: |
  Hotel selection based on condition priority and first true rule evaluation
---

# Hotel Selection with Condition Priority

## Purpose
Select hotel based on condition priority evaluation using a shared capability

## When to Use
- When determining hotel selection based on business trip conditions
- When evaluating condition a (meeting time), b (arrival method), c (stay duration), or d (arrival time)

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection | provides: condition-based hotel selection]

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
