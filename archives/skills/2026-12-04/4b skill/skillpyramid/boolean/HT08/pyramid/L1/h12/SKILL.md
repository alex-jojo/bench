---
name: HT-ht08-h12
description: |
  Determine the correct hotel based on the first true condition among a, b, c, d, e, or f. Overrides with specific rule for train arrivals.
---

# Hotel Selection Logic

## Purpose
Determine the correct hotel by evaluating conditions in order, with a specific rule for train arrivals.

## When to Use
- When conditions a, b, c, d, e, or f are true in sequence
- Specifically, when condition b (train arrival) is true

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three-night stay)
- Condition d (arrival at 22:00 or later)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
1. Check if condition a is true (meeting before 09:00). If true, select hotel based on a's rule.
2. If condition a is false, check if condition b is true (train arrival). If true, [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel].
3. If condition b is false, check if condition c is true (three-night stay). If true, select hotel based on c's rule.
4. If condition c is false, check if condition d is true (arrival at 22:00 or later). If true, select hotel based on d's rule.
5. If condition d is false, check if condition e is true (first visit). If true, select hotel based on e's rule.
6. If condition e is false, check if condition f is true (multiple guests). If true, select hotel based on f's rule.
7. If all conditions are false, use the default hotel selection logic.

## Verification
- Confirm the first true condition in the sequence
- Validate that condition b (train arrival) triggers the Yunbo Hotel rule
- Ensure other conditions are evaluated in order when b is false

## Constraints / Guardrails
- Only applies when conditions are evaluated in sequence
- Overrides other conditions if b is the first true condition
- Does not apply to flights, buses, or cars (condition b is false)

## Output
The contract hotel based on the first true condition, with Yunbo Hotel specifically when condition b (train arrival) is true.
