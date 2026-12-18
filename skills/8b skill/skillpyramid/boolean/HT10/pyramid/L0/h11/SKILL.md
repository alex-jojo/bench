---
name: HT-ht10-h11
description: |
  Select Qinglan Hotel when three consecutive nights (condition c) is the first true condition in the evaluation sequence
---

# Hotel Selection for Three-Night Stay

## Purpose
Select **Qinglan Hotel** when the trip meets the criteria for three consecutive nights (condition c) and this condition is the first true condition in the evaluation sequence.

## When to Use
When the trip includes at least three consecutive nights (condition c is true) and this condition is evaluated before conditions a or b in the condition-order-evaluation logic.

## Inputs / Expected Context
- Condition c: At least three consecutive nights
- Reuse of condition-order-evaluation to ensure proper evaluation sequence

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a, b, and c are evaluated in sequence | provides: first-true-condition logic]
2. If condition c is the first true condition in the sequence, select **Qinglan Hotel** as the required hotel.

## Verification
Confirm that condition c is the first true condition in the evaluation sequence and that **Qinglan Hotel** is selected as the result.

## Constraints / Guardrails
- Only applies when condition c is the first true condition in the evaluation sequence
- Does not override hotel selections from conditions a or b if they are true first
- Assumes proper implementation of condition-order-evaluation logic

## Output
**Qinglan Hotel** when condition c is the first true condition in the evaluation sequence
