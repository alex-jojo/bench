---
name: OD-od11-h05
description: |
  Apply "CNY 20 off" when the first condition (store-brand item) is met via shared evaluation
---

# CNY 20 Off Promotion Application

## Purpose  
Apply the "CNY 20 off" promotion when the first evaluated condition (presence of a store-brand item) is true, delegating logic to shared promotion evaluation.

## When to Use  
When the order includes a store-brand item (fact e) and the shared promotion evaluation determines this condition triggers "CNY 20 off" before other conditions.

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order).  
- The shared promotion evaluation workflow with ordered conditions.  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: ordered condition check | provides: first applicable promotion label]  
2. If the shared evaluation returns "CNY 20 off", apply this promotion.  

## Verification  
Confirm the promotion matches the first true condition in the shared evaluation sequence, with "CNY 20 off" being triggered by fact e (store-brand item) when evaluated first.

## Constraints / Guardrails  
- This skill only applies the "CNY 20 off" promotion; other promotions are handled by the shared evaluation.  
- Fact e must be true for this promotion to be considered in the shared evaluation order.  

## Output  
The "CNY 20 off" promotion label if the shared evaluation identifies fact e as the first true condition.
