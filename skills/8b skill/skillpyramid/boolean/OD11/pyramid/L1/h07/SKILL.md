---
name: od-11-h07
description: |
  Determines promotion for store-brand Saturday orders with "CNY 20 off" feedback handling
---

# Store-Brand Saturday Promotion Evaluation

## Purpose
Identifies promotions for orders containing store-brand items placed on weekends, with specific handling for invalid "CNY 20 off" feedback.

## When to Use
When evaluating promotions for orders with store-brand items (e) and Saturday (f) placements, after "CNY 20 off" is ruled out.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"
- Feedback indicating "CNY 20 off" is incorrect

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f | provides: promotion label]
2. If promotion label is "CNY 20 off":
   - Apply feedback rules to eliminate this option
   - Re-evaluate conditions with updated constraints
3. From remaining options ("Double points", "Free shipping", "No promotion"):
   - Prioritize promotions tied to e (store-brand) due to condition truth value
   - Default to "No promotion" if no conditions apply

## Verification
Confirm promotion selection excludes "CNY 20 off" and prioritizes store-brand-related options when applicable.

## Constraints / Guardrails
- Must use condition-evaluation-logic for core condition checking
- Cannot assume direct e→"Free shipping" mapping without verification
- Feedback handling must preserve original condition evaluation order

## Output
Promotion label from {"Double points", "Free shipping", "No promotion"} after excluding invalid "CNY 20 off"
