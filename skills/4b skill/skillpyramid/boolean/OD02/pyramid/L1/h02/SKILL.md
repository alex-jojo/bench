---
name: OD-od02-h02
description: |
  **Skill:**
---

**Skill:**  
If the order is placed on a Saturday or Sunday (f), the promotion is **Free shipping**, regardless of other conditions.  

**Explanation:**  
The order was placed on Saturday (f is true), triggering the promotion "Free shipping". The other facts (a, b, c, d, e) are not directly relevant here, but they must be part of the conditions in the store's logic. The key is that **f** (Saturday/Sunday) is the first true condition in the evaluation order, leading to the correct label.  

**Unresolved Alternative:**  
The store's conditions may involve other facts (e.g., membership or app usage) in earlier conditions, but in this case, **f** was the first true condition. The exact structure of the conditions is not fully clarified, but the correct promotion was determined by the Saturday/Sunday day.  

**Instance-Specific Guidance:**  
Check if the order day (f) is true first. If so, apply "Free shipping". If not, evaluate other conditions.

--- SKILL 2 ---
name: condition-based-promotion-assignment
description: Evaluates order conditions in sequence to apply the first valid promotion.

# Condition-Based Promotion Assignment

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence.

## When to Use
When determining promotions based on order conditions evaluated in a specific order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
1. Evaluate conditions in sequence: a → b → c → d → e → f
2. Apply the promotion associated with the first true condition
3. If no conditions are true, apply "No promotion"

## Verification
- Confirm the order facts match the evaluated conditions
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Promotion rules must be explicitly defined for each condition
- "No promotion" applies only when all conditions are false

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"

[reuse skill: condition-based-promotion-assignment | when: f is true | provides: promotion evaluation based on condition priority]
