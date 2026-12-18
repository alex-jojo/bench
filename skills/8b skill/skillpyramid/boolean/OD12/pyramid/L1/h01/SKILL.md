---
name: od-od12-h01
description: |
  Determine promotion for first orders using sequential condition evaluation with reused condition-checking logic.
---

# Promotion Decision for First Orders

## Purpose
Select the appropriate promotion for a customer's first order based on sequential condition evaluation using a reusable condition-checking skill.

## When to Use
When handling first-time orders (fact a) with membership status (fact b), app placement (fact c), and subtotal requirements (fact d).

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
[reuse skill: condition-evaluation-in-order | when: conditions a-f are evaluated | provides: first true condition result]

## Workflow
1. Use the Condition-Evaluation-In-Order skill to identify the first true condition from the ordered list.
2. Map the first true condition to its corresponding promotion:
   - If condition a (first order) is true → "Double points"
   - If condition d (subtotal ≥200) is true → "CNY 20 off"
   - If no conditions are true → "No promotion"
3. Return the mapped promotion as the final decision.

## Verification
Confirm the promotion aligns with the first true condition identified by the Condition-Evaluation-In-Order skill.

## Constraints / Guardrails
- Only use the Condition-Evaluation-In-Order skill for condition checking.
- Maintain the original promotion mapping logic for condition-to-promotion conversion.
- Ensure facts e (store-brand) and f (weekend) are excluded from condition evaluation.

## Output
The promotion label ("Double points", "CNY 20 off", or "No promotion") based on the first true condition.
