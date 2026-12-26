---
name: OD-od07-h15
description: |
  Applies "Free shipping" promotion when no other conditions (a, b, d) are met, using shared condition evaluation logic.
---

# OD-od07-h15 Promotion Rule

## Purpose
Applies the "Free shipping" promotion when no other conditions (a, b, d) are satisfied, using a shared condition evaluation process.

## When to Use
When determining promotions for orders where conditions a (first order), b (membership), and d (subtotal ≥200) are all false.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), d (subtotal ≥200)
- Evaluation order of conditions (a → b → d)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a, b, d | provides: promotion selection]
2. If the result is "No promotion":
   a. Verify that conditions a, b, and d are all false
   b. Apply "Free shipping" promotion
3. Otherwise, use the promotion determined by the first true condition in the evaluation sequence

## Verification
- Confirm "Free shipping" is applied only when a, b, and d are false
- Validate that condition evaluation follows the specified order

## Constraints / Guardrails
- Only evaluates conditions a, b, and d
- Cannot override the shared condition evaluation logic
- Requires accurate tracking of condition truth values

## Output
Promotion label determined by the shared condition evaluation process, defaulting to "Free shipping" when a, b, and d are false
