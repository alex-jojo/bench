---
name: OD-od02-h06
description: |
  **Skill:**
---

**Skill:**  
Applies promotion based on order conditions using shared logic.

# OD-od02-h06

## Purpose
Applies promotion based on order conditions using shared logic.

## When to Use
When determining promotions for first-order customers with membership status.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: a and b are true | provides: promotion evaluation]
1. Delegate promotion determination to shared logic
2. The shared skill evaluates conditions in sequence (a → b → c → d → e → f)
3. Applies "Double points" when a and b are true, following the first true condition rule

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
