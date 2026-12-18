---
name: od-od12-h15
description: |
  Applies "Free shipping" promotion when condition d is the first true condition in sequential evaluation.
---

# Promotion Decision for Free Shipping

## Purpose
Apply "Free shipping" promotion when condition d (subtotal ≥ CNY 200) is the first true condition in the ordered evaluation.

## When to Use
When evaluating promotions for orders where "Free shipping" is a valid option, specifically when condition d is prioritized in the condition sequence.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions a-f are evaluated in order | provides: first true condition result]
2. If the first true condition is d (subtotal ≥ CNY 200), apply "Free shipping".
3. If no conditions are true, default to "No promotion".

## Verification
Confirm that "Free shipping" is applied only when d is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Relies on Condition-Evaluation-In-Order to handle condition ordering and truth checking.
- Assumes condition d is valid for "Free shipping" in this specific promotion mapping.
- Default to "No promotion" if all conditions fail.

## Output
"Free shipping" if condition d is first true, otherwise "No promotion".
