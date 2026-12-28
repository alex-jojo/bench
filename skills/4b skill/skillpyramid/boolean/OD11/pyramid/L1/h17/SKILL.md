---
name: OD-od11-h17
description: |
  Applies "CNY 20 off" promotion when order meets specific criteria, delegating to a canonical skill for consistency.
---

# OD-od11-h17: CNY 20 Off Promotion Logic

## Purpose
Applies "CNY 20 off" promotion when order meets specific criteria, delegating to a canonical skill for consistency.

## When to Use
- When merchandise subtotal is ≥ CNY 200 (d = true)  
- And the order includes a store-brand item (e = true)  

## Inputs / Expected Context
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion]  
2. If the above reuse fails, evaluate remaining conditions (a, b, c, f) in order.  
3. If no conditions are met, apply default "No promotion".  

## Verification
- Confirm d and e are true before delegating to the canonical skill.  
- Validate that other conditions (a, b, c, f) are false if the reuse fails.  

## Constraints / Guardrails
- Only delegates to cny-20-off-store-brand when both d and e are true.  
- Does not override higher-priority promotions (e.g., "Double points" for members).  

## Output
"CNY 20 off" promotion applied when d and e are true; otherwise, default to "No promotion".
