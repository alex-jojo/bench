---
name: OD-od12-h03
description: |
  Determine promotion when "Free shipping" is invalid by evaluating sequential conditions using a reusable condition evaluation skill.
---

# Promotion Determination (Excluding Free Shipping)

## Purpose
Identify the correct promotion from ["Double points", "CNY 20 off", "No promotion"] after ruling out "Free shipping", using sequential condition evaluation via a reusable skill.

## When to Use
When the submitted label "Free shipping" is incorrect, and the first true condition among ordered facts (a-f) needs to be evaluated for remaining promotions.

## Inputs / Expected Context
- Six facts (a-f) with boolean values: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Predefined condition order for evaluation.
- Evidence ruling out "Free shipping" as the correct promotion.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions need sequential checking | provides: first true condition result]
2. Map the evaluation result to the promotion:
   - If "Double points" is returned, select "Double points".
   - If "CNY 20 off" is returned, select "CNY 20 off".
   - If "No promotion" is returned, confirm no applicable promotion exists.
3. Validate against the observation's feedback to refine condition ordering analysis.

## Verification
Confirm the promotion selection aligns with the observation's feedback (e.g., "Free shipping" is ruled out, leaving other options).

## Constraints / Guardrails
- Must use the predefined condition order from Condition-Evaluation-In-Order.
- Cannot assume condition precedence beyond what's explicitly stated in the observation.
- Preserves the original skill's focus on resolving between "Double points", "CNY 20 off", and "No promotion".

## Output
The correct promotion label from ["Double points", "CNY 20 off", "No promotion"] based on the first true condition.
