---
name: OD-od01-h08
description: |
  **Skill:**
---

**Skill:**  
If the customer is a "Member" (fact b), the promotion is "Double points". If the order includes a store-brand item (fact e) and was placed on Saturday/Sunday (fact f), the promotion is "CNY 20 off". If the merchandise subtotal is at least CNY 200 (fact d), the promotion is "Free shipping". Otherwise, the default is "No promotion".  

**Instance-Specific Guidance:**  
- **Fact b (Member)** is true, so "Double points" applies.  
- **Facts e (store-brand item) and f (Saturday)** are also true, but since condition 1 (b) is checked first, it overrides the other possibilities.  
- **Fact d (subtotal ≥200)** is false, so "Free shipping" is not applicable.  

**Unresolved Alternative:**  
If the conditions were structured to prioritize e and f over b, "CNY 20 off" might apply. However, the feedback confirms "Double points" as correct, indicating that fact b takes precedence.  

**Label:** "Double points" (confirmed correct).

# Evaluate Promotion Conditions

## Purpose
Determines the correct promotion by evaluating conditions in sequence and applying the first true condition.

## When to Use
- When assessing promotions based on order characteristics (first order, membership, app usage, subtotal, store-brand item, weekend placement).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: order facts a, b, c, d, e, f | provides: promotion applied based on first true condition]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
