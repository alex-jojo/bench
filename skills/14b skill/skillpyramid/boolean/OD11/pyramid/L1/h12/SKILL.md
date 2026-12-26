---
name: OD-od11-h12
description: |
  **Skill for Instance H12** with promotion evaluation reuse
---

# Promotion Evaluation for Instance H12

## Purpose  
Determine applicable promotion for a customer order by delegating condition evaluation to a shared skill, using specific fact combinations and prioritization rules.

## When to Use  
When the customer is a **Member** (b) and the order was placed on **Saturday/Sunday** (f), but none of the following conditions are met:  
- First order (a) **AND** subtotal ≥ CNY 200 (d)  
- App placement (c) **AND** store-brand item (e)  
- Store-brand item (e) **AND** weekend order (f)  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Three predefined conditions:  
  1. `a AND d` (Double points)  
  2. `c AND e` (CNY 20 off)  
  3. `e AND f` (Free shipping)  
- Default promotion: "No promotion"  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion conditions | provides: promotion label]  
   - Pass the six facts (a, b, c, d, e, f)  
   - Define three conditions:  
     - Condition 1: `a AND d` → "Double points"  
     - Condition 2: `c AND e` → "CNY 20 off"  
     - Condition 3: `e AND f` → "Free shipping"  
   - Set default: "No promotion"  

2. If the shared skill returns "No promotion" (due to all conditions failing), confirm this matches the scenario where b (Member) and f (weekend) are true but no overriding conditions apply.  

## Verification  
Confirm the shared skill returns "No promotion" when:  
- b (Member) and f (weekend) are true  
- a, c, d, e are false  
- Conditions `a AND d`, `c AND e`, and `e AND f` are all false  

## Constraints / Guardrails  
- The shared skill must be used for all promotion logic to ensure consistency  
- Do not manually check conditions; rely solely on the shared evaluation  
- Ensure the three conditions and default are correctly passed to the shared skill  

## Output  
Promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the shared evaluation of conditions.
