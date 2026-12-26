---
name: od-od08-h06
description: |
  **Determine "Free shipping" promotion for store-brand weekend orders**
---

# Determine Free Shipping Promotion for Store-Brand Weekend Orders

## Purpose  
Apply "Free shipping" promotion when an order includes a store-brand item and was placed on a weekend, using shared evaluation logic.

## When to Use  
When evaluating if an order qualifies for "Free shipping" based on store-brand item (`e`) and weekend placement (`f`).

## Inputs / Expected Context  
- Boolean facts: `e` (store-brand item), `f` (weekend order)  
- Three ordered conditions (with this condition as first)  
- Default promotion label ("No promotion")

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions | provides: promotion application]  
   - Define conditions:  
     1. `e` AND `f` → "Free shipping"  
     2. (Other conditions defined in related instance skills)  
     3. (Other conditions defined in related instance skills)  
   - Set default promotion: "No promotion"  
   - Execute evaluation using shared logic  

## Verification  
Confirm "Free shipping" is applied when `e` and `f` are true, and default is used otherwise.

## Constraints / Guardrails  
- This skill only defines the first condition in the ordered set  
- Other conditions must be defined in the broader evaluation context  
- Ensure all six facts are used exactly once across all conditions  

## Output  
Promotion label ("Free shipping" or fallback from shared evaluation)
