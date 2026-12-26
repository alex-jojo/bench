---
name: condition-evaluation-order
description: |
  Evaluates conditions in a strict sequence to determine the first true condition for promotion selection.
---

# Condition Evaluation Order

## Purpose
Selects the correct promotion by evaluating conditions in a predefined sequence, applying the first true condition.

## When to Use
When resolving promotions based on customer order attributes and condition precedence.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. Check condition a (first order). If true, apply promotion tied to a.
2. If a is false, check condition b (membership). If true, apply promotion tied to b.
3. If b is false, check condition c (app). If true, apply promotion tied to c.
4. If c is false, check condition d (subtotal ≥200). If true, apply promotion tied to d.
5. If d is false, check condition e (store-brand). If true, apply promotion tied to e.
6. If e is false, check condition f (weekend). If true, apply promotion tied to f.
7. If all conditions are false, apply default "No promotion".

## Verification
- Validate that the first true condition in the sequence triggers the promotion.
- Confirm "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Cannot override condition precedence or modify condition logic.
- Requires accurate tracking of condition truth values.

## Output
Promotion label determined by the first true condition in the evaluation sequence.

[reuse skill: condition-evaluation-order | when: conditions need evaluation | provides: sequential condition checking]
