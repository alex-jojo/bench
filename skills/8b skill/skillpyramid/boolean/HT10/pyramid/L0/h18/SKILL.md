---
name: HT-ht10-h18
description: |
  Select Yunbo Hotel when condition a (early meeting) is met, using standardized condition evaluation logic
---

# Hotel Selection for Condition a

## Purpose
Select Yunbo Hotel when condition a (a meeting starts strictly before 09:00 on the day after check-in) is true, using the standardized condition evaluation framework.

## When to Use
When evaluating hotel options and condition a is determined to be true through the standardized condition evaluation process.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition evaluation results from the shared condition-order-evaluation logic

## Workflow
1. [reuse skill: condition-order-evaluation | when: evaluate conditions | provides: first true condition]
2. If the first true condition is **a**, select **Yunbo Hotel** as the required contract hotel.

## Verification
Confirm that condition a is evaluated first and that Yunbo Hotel is selected when the meeting starts strictly before 09:00 on the day after check-in.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence
- Relies on the standardized condition evaluation order (a → b → c)
- Does not handle hotel selection for other conditions (b, c, d, e, f)

## Output
Yunbo Hotel selection when condition a is the first true condition in the evaluation sequence
