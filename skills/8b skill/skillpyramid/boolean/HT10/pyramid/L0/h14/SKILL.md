---
name: HT-ht10-h14
description: |
  Hotel selection for instance where condition a is true, using shared condition evaluation logic
---

# Hotel Selection for Condition A Instance

## Purpose
Select the correct hotel when condition a (early meeting) is the first true condition in the evaluation sequence.

## When to Use
When evaluating hotel options for a trip where condition a is true, and the first true condition in the sequence (a → b → c) determines the outcome.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for trains, false for coach/flight/car)
- Condition c: At least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on the trip

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a, b, c are evaluated | provides: first true condition]
2. If the first true condition is a, select the hotel associated with condition a (Songting Hotel, Yunbo Hotel, or Qinglan Hotel).
3. If the first true condition is not a, use the default hotel selection based on remaining conditions (d, e, f).

## Verification
Confirm that condition a is the first true condition and validate that the associated hotel is selected before evaluating subsequent conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order: a > b > c.
- The first true condition overrides all others in the sequence.
- The default selection is only used when a, b, c are all false.
- Hotel selection for condition a is determined by task-specific mapping rules.

## Output
The hotel selected based on condition a being the first true condition, or the default when all conditions are false.
