---
name: od-od08-h02
description: |
  Promotion determination for instance H02 using shared evaluation logic
---

# Promotion Determination for Instance H02

## Purpose
Determine the correct promotion for a customer order based on specific fact combinations and instance-specific rules, leveraging a shared evaluation framework.

## When to Use
When processing an order for instance H02 with known facts (a-f) and needing to apply the correct promotion based on condition evaluation.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Instance-specific promotion mapping rules

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions | provides: promotion label]
2. If the shared evaluation returns "Double points", apply "CNY 20 off" instead based on instance-specific rules.
3. Verify that the promotion mapping aligns with the combination of b (Member), c (App), and d (Subtotal ≥ 200) being true in this case.

## Verification
Confirm that "CNY 20 off" is applied when b, c, and d are true, overriding the default "Double points" mapping from the shared evaluation.

## Constraints / Guardrails
- Must prioritize "CNY 20 off" over "Double points" when b, c, and d are all true.
- Ensure the shared evaluation logic is used exactly once for condition processing.

## Output
The applied promotion label ("CNY 20 off" in this case) based on shared evaluation and instance-specific rules.
