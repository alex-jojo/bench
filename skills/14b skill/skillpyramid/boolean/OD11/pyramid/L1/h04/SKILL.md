---
name: OD-od11-h04
description: |
  **Skill Induction with Reused Subtotal Check:**
---

**Skill Induction:**  
When all six facts (a, b, c, d, e, f) are true, the promotion is **not** "Double points" (as submitted in this case). This suggests that the first applicable condition does not map to "Double points" for this order. The correct promotion likely corresponds to a different condition, such as **"CNY 20 off"** or **"Free shipping"**, based on the order's fulfillment of multiple conditions. However, the exact mapping of conditions to labels remains unresolved due to limited feedback.  

**Unresolved Alternatives:**  
- The first true condition could be **c AND d** (app + subtotal ≥200) → "CNY 20 off"  
- Or **e OR f** (store-brand + weekend) → "Free shipping"  
- Or a default of "No promotion" if all conditions fail.  

# Check Promotion Conditions with Reused Subtotal Validation

## Purpose
Determine the applicable promotion by evaluating conditions in order, reusing the merchandise subtotal check for "CNY 20 off" eligibility

## When to Use
When evaluating promotion eligibility for orders with multiple potential conditions, specifically when the "CNY 20 off" promotion depends on merchandise subtotal

## Inputs / Expected Context
- All six facts (a, b, c, d, e, f)
- Promotion conditions hierarchy (must be checked in order)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: d ≥ CNY 200 | provides: subtotal eligibility check]

## Workflow
1. Evaluate conditions in order: 
   - Check if condition 1 (c AND d) is true using [reuse skill: check-merchandise-subtotal-for-cny20-off | when: d ≥ CNY 200 | provides: subtotal eligibility check]
   - If true, apply "CNY 20 off" promotion
   - If false, check condition 2 (e OR f)
   - If true, apply "Free shipping" promotion
   - If all conditions false, apply default "No promotion"

## Verification
Confirm the reuse reference correctly identifies subtotal eligibility and conditions are evaluated in the correct order

## Constraints / Guardrails
- This check only applies to the "CNY 20 off" promotion
- Does not consider other factors like membership status, order channel, or weekend placement
- Must be evaluated in the correct condition order as per task definition

## Output
Promotion label determined by the first applicable condition or default
