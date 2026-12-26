---
name: condition-evaluation-logic
description: |
  Evaluates conditions a > b > c > d > e > f in order and selects the hotel corresponding to the first true condition.
---

# Condition Evaluation Logic

## Purpose
Determines the correct hotel by evaluating conditions in a fixed priority order (a > b > c > d > e > f) and selecting the hotel associated with the first true condition.

## When to Use
- When selecting a hotel based on trip itinerary details
- When conditions a-f are part of the decision-making framework

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition evaluation required | provides: prioritized condition checking]
2. Check condition a (meeting before 09:00 on check-in day)
3. If a is true, select hotel mapped to a
4. Else, check condition b (train intercity leg)
5. If b is true, select hotel mapped to b
6. Else, check condition c (three consecutive nights)
7. If c is true, select hotel mapped to c
8. Else, check condition d (arrival after 22:00)
9. If d is true, select hotel mapped to d
10. Else, check condition e (first visit)
11. If e is true, select hotel mapped to e
12. Else, check condition f (multiple travelers)
13. If f is true, select hotel mapped to f
14. Else, use default hotel selection

## Verification
- Confirm the first true condition in the evaluation sequence
- Validate hotel selection matches the condition's mapped option

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Only the first true condition determines the selection
- Hotel mappings are task-specific and vary across implementations

## Output
Hotel name corresponding to the first true condition in the evaluation sequence
