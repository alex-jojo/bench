---
name: od-od12-h08
description: |
  Applies "Double points" promotion for first-time orders using shared condition evaluation logic.
---

# Promotion Decision for First Orders

## Purpose
Apply "Double points" promotion for first-time orders using shared condition evaluation logic.

## When to Use
When evaluating promotions for orders meeting fact **a** (first order) and other conditions in sequence.

## Inputs / Expected Context
- Facts a (first order), b (member), d (subtotal ≥200), e (store-brand), f (weekend)
- Predefined condition order: a → b → d → e → f → default

## Workflow
[reuse skill: condition-evaluation-in-order | when: conditions a-f are known | provides: first true condition result]
1. Pass facts a-f and condition order to the shared evaluation skill
2. If the result is condition **a**, apply "Double points" promotion
3. If all conditions fail, default to "No promotion"

## Verification
Confirm "Double points" is selected when **a** is true and no higher-priority condition exists.

## Constraints / Guardrails
- Must use exact condition order: a → b → d → e → f → default
- Cannot override **a** priority even if **f** (Saturday) is true
- Requires complete facts a-f for accurate evaluation

## Output
"Double points" promotion when **a** is first true, otherwise "No promotion"
