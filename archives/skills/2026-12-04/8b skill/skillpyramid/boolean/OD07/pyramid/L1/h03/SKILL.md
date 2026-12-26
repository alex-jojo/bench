---
name: OD-od07-h03
description: |
  Determines promotion using the condition evaluation order skill to ensure correct precedence.
---

# Promotion Decision for Store-Brand Items

## Purpose
Selects the appropriate promotion by leveraging the standardized condition evaluation order to ensure correct precedence.

## When to Use
When resolving promotions for orders containing store-brand items (e), first orders (a), or placed on weekends (f).

## Inputs / Expected Context
- Condition facts a (first order), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
[reuse skill: Condition-Evaluation-Order | when: conditions a, e, f are present | provides: promotion based on evaluation order]
1. Trigger the condition evaluation order skill with available facts a, e, f.
2. The skill evaluates conditions in sequence: a → b → c → d → e → f.
3. The first true condition determines the promotion (e.g., "Free shipping" for e, "CNY 20 off" for f).
4. If all conditions are false, defaults to "No promotion".

## Verification
- Confirm the promotion aligns with the first true condition in the evaluation sequence.
- Validate "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on accurate condition truth values for a, e, f.
- Cannot override the predefined evaluation order.
- Requires the Condition-Evaluation-Order skill to be available.

## Output
Promotion label determined by the first true condition in the evaluation sequence.
