---
name: OD-od02-h17
description: |
  Determines promotion when store-brand item (e) is present by delegating condition evaluation to a shared logic skill.
---

# OD-od02-h17: Store-Brand Promotion Check

## Purpose
Identifies promotions when an order includes a store-brand item (e) by leveraging shared condition evaluation logic.

## When to Use
When an order contains a store-brand item (fact e) and promotion selection requires condition-based prioritization.

## Inputs / Expected Context
- Boolean fact e (store-brand item present)
- Three ordered conditions using facts a, b, c, d, e, f exactly once
- Promotion options: "Double points", "CNY 20 off", "Free shipping"

## Workflow
1. Confirm store-brand item presence (fact e is true).
2. [reuse skill: Condition-Evaluation-Logic | when: e is true | provides: ordered condition check]
3. Use the first true condition from the evaluation to select the promotion.
4. Exclude "No promotion" as e rules it out; final selection is among remaining options.

## Verification
Confirm promotion is not "No promotion" and matches the first true condition from the shared evaluator.

## Constraints / Guardrails
- Must use Condition-Evaluation-Logic for condition prioritization
- Cannot override promotion selection from the shared logic
- Requires fact e to be true for this skill to apply

## Output
Promotion label: "Double points", "CNY 20 off", or "Free shipping" (never "No promotion")
