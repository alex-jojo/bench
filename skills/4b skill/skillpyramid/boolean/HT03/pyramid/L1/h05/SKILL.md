---
name: HT-ht03-h05 (Rewritten)
description: |
  Selects the hotel based on the first true condition among a, b, c, d, e, f, with delegation to train-arrival-songting-selection when condition b (train arrival) is true and is the first true condition.
---

## Purpose
Selects the hotel based on the first true condition among a, b, c, d, e, f, with delegation to train-arrival-songting-selection when condition b (train arrival) is true and is the first true condition.

## When to Use
- When determining the hotel based on the first true condition among a, b, c, d, e, f.
- Specifically delegates to train-arrival-songting-selection when condition b (train arrival) is true and is the first true condition.

## Inputs / Expected Context
- Condition a, b, c, d, e, f (as per the original skill).
- The train-arrival-songting-selection skill is available for delegation when condition b is true and is the first true condition.

## Workflow
1. Check if condition a is true. If true, select **Songting Hotel**.
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on train arrival]
3. If condition b is false, check condition c (three consecutive nights). If true, proceed to next conditions.
4. Check condition d (arrival at or after 22:00 on check-in date). If true, select **Hechuan Hotel**.
5. Check condition f (at least two travelers). If true, select **Qinglan Hotel**.
6. If no conditions are true, default to **Yunbo Hotel**.

## Verification
- Confirm that the first true condition is correctly evaluated.
- Ensure delegation to train-arrival-songting-selection occurs when condition b is true and is the first true condition.

## Constraints / Guardrails
- Delegation to train-arrival-songting-selection only occurs when condition b is true and is the first true condition.
- Original condition a takes precedence over condition b if both are true.

## Output
- The hotel is selected based on the first true condition among a, b, c, d, e, f, with train-arrival-songting-selection used when condition b is true.
