---
name: condition-evaluation
description: |
  Evaluates conditions in order and selects the appropriate hotel based on the first true condition
---

# Condition Evaluation

## Purpose
Selects the appropriate hotel based on the first true condition from a predefined order.

## When to Use
When determining the required hotel for a business trip based on trip-specific conditions.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. Check if condition `a` (meeting before 09:00) is true. If yes, select associated hotel.
2. If `a` is false, check condition `b` (train arrival). If true, select associated hotel.
3. If `b` is false, check condition `c` (three consecutive nights). If true, select associated hotel.
4. If `c` is false, check condition `d` (arrival after 22:00). If true, select associated hotel.
5. If `d` is false, check condition `e` (first visit). If true, select associated hotel.
6. If `e` is false, check condition `f` (multiple travelers). If true, select associated hotel.
7. If all conditions are false, use the default hotel option (Songting Hotel).

## Verification
Confirm the selected hotel matches the first true condition's mapping in the task-specific rules.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The first true condition overrides all subsequent conditions.
- The default option is only used when all conditions are false.

## Output
The hotel selected based on the first true condition from the evaluation sequence.

[reuse skill: condition-evaluation | when: condition-checking required | provides: ordered condition evaluation]
