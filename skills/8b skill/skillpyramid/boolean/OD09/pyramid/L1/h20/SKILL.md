---
name: od09-h20
description: |
  Determines promotion by reusing condition-evaluation-sequence to check conditions a-f in order
---

# Promotion Decision for Saturday Orders

## Purpose
Applies the correct promotion by leveraging the shared condition-evaluation-sequence skill to determine the first true condition among a-f.

## When to Use
When evaluating promotions for orders placed on Saturday (f) with potential store-brand items (e) and subtotals ≥200 (d).

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., f → Free shipping, e → No promotion)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f | provides: first true condition result]
1. Delegates condition checking to condition-evaluation-sequence
2. Applies promotion based on the first true condition's mapping:
   - If f (Saturday) is first true → "Free shipping"
   - If e (store-brand) is first true → "No promotion"
   - If d (subtotal ≥200) is first true → "CNY 20 off"
   - If a (first order) is first true → "Double points"
   - If c (app) is first true → "CNY 20 off"
   - Default: "No promotion" if all false

## Verification
Confirm promotion matches the first true condition from condition-evaluation-sequence. Validate that Saturday (f) takes precedence if applicable.

## Constraints / Guardrails
- Must use exact condition-evaluation-sequence order (a-f)
- Promotion mappings must align with condition triggers
- Cannot override condition-evaluation-sequence's default behavior

## Output
The promotion applied based on the first true condition in the evaluation sequence
