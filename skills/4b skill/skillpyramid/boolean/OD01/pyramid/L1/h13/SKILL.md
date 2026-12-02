---
name: OD-od01-h13
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: evaluate-promotion-conditions | when: c and d | provides: promotion decision]  
If the reuse skill determines "CNY 20 off" as the applicable promotion, apply it. Otherwise, follow the default logic.

**Untested Possibility:**  
A condition combining **e** (store-brand item) and **d** (subtotal) might also apply, but the feedback confirms the correct promotion is "CNY 20 off", so this is not needed.  

**Instance-Specific Guidance:**  
Check **c** and **d** first. If both are true, apply "CNY 20 off". Otherwise, evaluate other conditions.  

**Unresolved Alternative:**  
If **e** (store-brand item) is true and **d** is true, could it also trigger "CNY 20 off"? The feedback does not clarify this, so it remains unresolved.

# Evaluate Promotion Conditions for CNY 20 Off

## Purpose
Applies "CNY 20 off" promotion when the order is placed through the app (c) and meets the subtotal threshold (d).

## When to Use
- When the order is placed via the app and the merchandise subtotal is at least CNY 200.
- As a specific case within the broader promotion evaluation logic.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: c and d | provides: promotion decision]
If the reuse skill determines "CNY 20 off" as the applicable promotion, apply it. Otherwise, follow the default logic.

## Verification
- Confirm the "CNY 20 off" promotion is applied only when **c** and **d** are true.
- Validate that the reuse skill correctly delegates to the broader evaluation logic.

## Constraints / Guardrails
- Only applies "CNY 20 off" when **c** and **d** are true.
- Delegates to the general promotion evaluator for condition prioritization.
- Does not override the broader evaluation logic.

## Output
- "CNY 20 off" if **c** and **d** are true; otherwise, the result from the broader promotion evaluator.
