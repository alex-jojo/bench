---
name: OD-od01-h12
description: |
  **Skill:**
---

**Skill:**  
Delegates promotion evaluation to a centralized logic for order conditions.

**Observations:**  
- The order was placed via the app (**c = true**) and the subtotal was 218 CNY (**d = true**), satisfying the first condition.  
- The first condition is checked first, so the promotion is "Free shipping".  

**Unresolved Alternatives:**  
- If the first condition had been false, the second condition (e.g., "f or e") might have applied, but in this case, the first condition is true.  
- The default ("No promotion") is only used if all three conditions are false.  

**Instance-Specific Guidance:**  
- Always check the first condition first.  
- "Free shipping" is triggered by **c and d** in this case.  
- The order day (**f = true**) and membership status (**b = false**) are unused in this scenario.

# Evaluate Free Shipping Conditions

## Purpose
Determines the correct promotion by delegating to a centralized evaluation logic for order conditions.

## When to Use
- When assessing promotions based on order characteristics (app usage, subtotal, etc.).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: c and d | provides: promotion decision]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
