---
name: OD-od06-h02
description: |
  **Skill:**
---

Apply "Double points" promotion for orders meeting specific conditions, using a shared condition-evaluation framework  

# OD-od06-h02 - Member Subtotal & Store-Brand Promotion

## Purpose  
Apply the "Double points" promotion when the customer is a Member (b), merchandise subtotal is ≥ CNY 200 (d), and the order includes a store-brand item (e), using a shared condition-evaluation framework  

## When to Use  
- When evaluating promotions for orders with a **Member** status, **subtotal ≥ CNY 200**, and **store-brand item**  
- When prioritizing condition checks with a default fallback  

## Inputs / Expected Context  
- Boolean flags for facts: a (first order), b (Member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Three ordered conditions:  
  1. **b** → "Double points"  
  2. **d AND e** → "CNY 20 off"  
  3. **a AND d AND e** → "Free shipping"  
- Default promotion: "No promotion"  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion conditions | provides: first applicable promotion label]  
2. Use the result from the shared evaluation to determine the applied promotion  

## Verification  
Confirm the shared evaluation correctly identifies the first true condition (b, d AND e, or a AND d AND e) or defaults to "No promotion"  

## Constraints / Guardrails  
- Conditions must be checked in strict priority order (1 → 2 → 3)  
- Assumes facts a-f are pre-validated and available in context  
- Default is only applied when all three conditions explicitly fail  

## Output  
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on condition evaluation
