---
name: promotion-assignment-sequential-evaluation
description: |
  Abstract skill for evaluating promotions through ordered condition checks
---

# Promotion Assignment via Sequential Condition Evaluation

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## When to Use
When assessing promotion eligibility based on customer order attributes (a-f) with strict evaluation order precedence.

## Inputs / Expected Context
- Six binary facts (a-f) about the order: first order status, membership, app usage, subtotal ≥ CNY200, store-brand item, weekend order
- Three predefined conditions composed of fact combinations
- Default "No promotion" fallback

## Workflow
1. Define three conditions using fact combinations (each fact used exactly once)
2. Evaluate conditions in sequence: check condition 1 → if true, apply corresponding promotion
3. If condition 1 is false, check condition 2 → apply promotion if true
4. If condition 2 is false, check condition 3 → apply promotion if true
5. If all conditions are false, apply default "No promotion"

## Verification
Confirm the correct promotion was selected by verifying: 
- The first true condition was correctly identified
- No higher-priority condition was overlooked
- Default was applied only when all conditions failed

## Constraints / Guardrails
- Each fact must be used exactly once across all conditions
- Evaluation order strictly determines outcome
- No condition can reference facts not explicitly defined in the task
- Default is only used when all three conditions are false

## Output
Applicable promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
