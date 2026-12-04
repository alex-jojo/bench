---
name: od-od08-h16
description: |
  **Specific case confirming "No promotion" when conditions are unmet**
---

# Confirm No Promotion for Member with Store-Brand Item but Unmet Conditions

## Purpose  
Validate that **"No promotion"** is applied when a member purchases a store-brand item but fails to meet any of the three ordered conditions (e.g., non-weekend order, non-app placement, or low subtotal).

## When to Use  
When the customer is a *Member* (b) with a *store-brand item* (e), but the order was not placed on *Saturday/Sunday* (f is false), not via the *app* (c is false), and *subtotal < CNY 200* (d is false).

## Inputs / Expected Context  
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions (each using 1-3 facts)  
- Default promotion label: "No promotion"  

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: six boolean facts and three ordered conditions | provides: promotion label]  
2. Confirm that the three conditions (likely involving combinations like `b AND f`, `e AND c`, `d`) are all false.  
3. Verify that the default "No promotion" is applied when no conditions are met.  

## Verification  
Ensure the shared evaluation skill correctly identifies all conditions as false and defaults to **"No promotion"** for this specific scenario.  

## Constraints / Guardrails  
- This case explicitly rules out promotions relying on `b` or `e` alone.  
- The six facts must be consumed exactly once across the three conditions.  

## Output  
Confirmation that **"No promotion"** is applied when all three conditions are unmet.
