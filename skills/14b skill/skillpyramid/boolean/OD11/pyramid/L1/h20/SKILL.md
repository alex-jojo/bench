---
name: OD-od11-h20
description: |
  **Skill for Instance H20** with promotion evaluation delegation
---

# Promotion Selection for Instance H20

## Purpose  
Select the applicable promotion for a customer's order by evaluating three ordered conditions using a shared evaluation mechanism.  

## When to Use  
When determining the promotion for an order with facts:  
- `a` (first order)  
- `b` (member status)  
- `c` (placed via app)  
- `d` (subtotal ≥ CNY 200)  
- `e` (store-brand item)  
- `f` (weekend order)  

## Inputs / Expected Context  
- Boolean values for facts `a`, `b`, `c`, `d`, `e`, `f`  
- Promotion labels: "Double points", "CNY 20 off", "Free shipping", "No promotion"  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion conditions | provides: promotion label]  
   - Define three conditions in sequence:  
     - **Condition 1**: `a AND b` → "Double points"  
     - **Condition 2**: `c AND d` → "Free shipping"  
     - **Condition 3**: `e OR f` → "CNY 20 off"  
   - Set default promotion: "No promotion"  

## Verification  
Confirm the promotion matches the first true condition in the specified order, using the exact fact combinations.  

## Constraints / Guardrails  
- Conditions must use all six facts exactly once across the three conditions.  
- The order of conditions is critical (e.g., `e OR f` may override `c AND d`).  
- Do not embed promotion logic in this skill; delegate to the shared evaluation mechanism.  

## Output  
The first applicable promotion label (e.g., "Double points", "CNY 20 off", "Free shipping", "No promotion") based on the evaluated conditions.
