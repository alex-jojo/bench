---
name: od-od08-h03
description: |
  **Skill for Instance H03**
---

# Evaluate Conditions for Free Shipping Promotion  

## Purpose  
Apply the "Free shipping" promotion when the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact `d`), using shared promotion evaluation logic.  

## When to Use  
When fact `d` is true and no higher-priority conditions override it in the promotion evaluation sequence.  

## Inputs / Expected Context  
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions (defined externally)  
- Default promotion label  

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: promotion evaluation | provides: promotion label]  
2. If the evaluation returns "Free shipping", confirm it was triggered by fact `d` meeting the condition.  

## Verification  
Ensure the reuse reference correctly delegates to the shared promotion evaluation logic and that "Free shipping" is applied only when fact `d` is true and not overridden by higher-priority conditions.  

## Constraints / Guardrails  
- Fact `d` must be used exactly once across all conditions.  
- This skill assumes the shared evaluation logic correctly prioritizes conditions.  

## Output  
"Free shipping" promotion label when fact `d` is true and no higher-priority conditions apply.
