---
name: OD-od12-h10
description: |
  Determines promotion for orders with store-brand items and weekend placements by evaluating condition priorities
---

# Promotion Evaluation for Store-Brand Weekend Orders

## Purpose
Evaluate promotions for orders containing store-brand items (e) placed on weekends (f), prioritizing condition checks for "CNY 20 off" using standardized logic.

## When to Use
When assessing promotions for orders that include store-brand merchandise (e) and were placed on weekends (f).

## Inputs / Expected Context
- Store-brand item presence (`e`)
- Weekend placement (`f`)
- Membership status (`b`)
- App placement (`c`)
- Subtotal amount (`d`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d conditions | provides: CNY 20 off eligibility]
2. If "CNY 20 off" is applicable, apply promotion.
3. If not, evaluate store-brand item (e) and weekend placement (f) for alternative promotions like "Double points" or "Free shipping".
4. If all conditions fail, default to "No promotion".

## Verification
Confirm "CNY 20 off" is applied when b, c, or d conditions are met. Validate weekend/store-brand logic overrides only when explicitly configured.

## Constraints / Guardrails
- Must use standardized condition-evaluation-cny20off for promotion eligibility.
- Weekend/store-brand logic must only override when explicitly defined in task context.
- Cannot apply "CNY 20 off" if b, c, or d conditions are false and other promotions are unavailable.

## Output
Promotion label: "CNY 20 off" if conditions b/c/d are met; otherwise "Double points"/"Free shipping"/"No promotion" based on e/f evaluation.
