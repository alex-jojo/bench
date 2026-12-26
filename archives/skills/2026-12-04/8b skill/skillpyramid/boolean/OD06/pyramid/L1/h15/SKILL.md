---
name: od-od06-h15
description: |
  Determines promotion based on condition priority using shared evaluation logic
---

# Promotion Decision Based on Condition Priority

## Purpose
Selects between "Free shipping" or "Double points" based on the priority of conditions involving store-brand items, Saturday orders, and subtotal thresholds.

## When to Use
- When evaluating promotions with ordered conditions (store-brand, Saturday, subtotal)
- When conditions must be checked in sequence for promotion selection

## Inputs / Expected Context
- Three ordered conditions: store-brand item (e), Saturday (f), subtotal ≥ CNY 200 (d)
- Default promotion: "No promotion"
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions e,f,d | provides: first true condition promotion]
2. Map the first true condition to its corresponding promotion:
   - If condition e (store-brand item) is true → "Free shipping"
   - If condition f (Saturday) is true → "Double points"
   - If condition d (subtotal ≥ CNY 200) is true → "Double points"
   - Default: "No promotion" if all conditions fail

## Verification
- Confirm the first true condition's promotion is applied
- Validate condition order matches e → f → d
- Ensure "CNY 20 off" is excluded per feedback

## Constraints / Guardrails
- Conditions must be ordered as e, f, d
- "CNY 20 off" is explicitly excluded in this instance
- Default "No promotion" only applies if all conditions fail

## Output
The promotion selected by the first true condition (Free shipping/Double points) or "No promotion" if none apply
