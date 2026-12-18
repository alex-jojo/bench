---
name: ht-ht10-h07
description: |
  Select Qinglan Hotel when condition c (three consecutive nights) is the first true condition in the evaluation sequence
---

# Hotel Selection for Three Consecutive Nights

## Purpose
Choose Qinglan Hotel when the trip includes at least three consecutive nights (condition c) and this condition is the first true among a, b, and c in the evaluation sequence.

## When to Use
When evaluating hotel options and condition c (three consecutive nights) is determined to be the first true condition in the priority order (a → b → c).

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for trains, false for coach/flight/car)
- Condition c: At least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on the trip

## Workflow
1. [reuse skill: condition-order-evaluation | when: evaluating conditions a, b, c | provides: first true condition]
2. If the first true condition is c, select **Qinglan Hotel**.
3. If condition c is not the first true condition, follow the default selection logic from condition-order-evaluation.

## Verification
Confirm that condition c is the first true condition in the evaluation sequence (a → b → c) before selecting Qinglan Hotel. Validate that other conditions (a, b, d, e, f) do not override this selection.

## Constraints / Guardrails
- Only applies when condition c is the first true condition in the evaluation sequence.
- Relies on condition-order-evaluation to determine the priority order of conditions.
- Does not specify hotel selection for cases where condition c is not the first true condition.

## Output
**Qinglan Hotel** if condition c is the first true condition in the evaluation sequence; otherwise, follows the default selection from condition-order-evaluation.
