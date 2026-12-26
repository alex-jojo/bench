---
name: OD-od07-h08
description: |
  Determines promotion based on condition evaluation and rules out "Double points" when specific conditions are met.
---

# OD-od07-h08 Promotion Rule

## Purpose
Applies promotion logic when conditions c (app) and d (subtotal ≥200) are true, while excluding "Double points" as a valid option.

## When to Use
When evaluating promotions for orders placed via the app with a subtotal of at least CNY 200.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are checked | provides: first true condition]
2. If conditions c (app) and d (subtotal ≥200) are both true:
   - Explicitly rule out "Double points" as a valid promotion label.
   - Evaluate remaining conditions (e, f) to determine between "CNY 20 off" or "Free shipping".
3. If no conditions are met, apply default "No promotion".

## Verification
- Confirm "Double points" is excluded when c and d are true.
- Validate that remaining conditions (e, f) correctly resolve to "CNY 20 off" or "Free shipping".
- Ensure "No promotion" is selected when all conditions fail.

## Constraints / Guardrails
- Cannot override the global condition evaluation order from Condition-Evaluation-Order.
- Requires accurate tracking of condition truth values.
- "Double points" exclusion is specific to this rule and does not affect other promotions.

## Output
Promotion label determined by condition evaluation, with "Double points" explicitly excluded when c and d are true.
