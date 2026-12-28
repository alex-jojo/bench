---
name: OD-od11-h05
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal is at least CNY 200 (d), the promotion is "CNY 20 off".  

**Observations:**  
- The order meets **d** (subtotal 218 CNY ≥ 200) and **e** (store-brand item) and **f** (Saturday).  
- The first true condition in the ordered checks is **d**, triggering "CNY 20 off".  
- **e** and **f** are not part of the conditions checked first, so they do not influence the promotion in this case.  

**Unresolved Alternative:**  
If the conditions were ordered differently (e.g., **e** first), the promotion might have been "No promotion" or another label. However, the given example confirms **d** is the first true condition.  

**Instance-Specific Guidance:**  
Check **d** first. If true, apply "CNY 20 off". Otherwise, proceed to next conditions.

# OD-od11-h05

## Purpose
Applies the "CNY 20 off" promotion based on the order's subtotal and store-brand item inclusion, delegating to a reusable rule.

## When to Use
- When the merchandise subtotal is ≥ CNY 200 (d = true)  
- And the order includes a store-brand item (e = true)  

## Inputs / Expected Context
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  

## Workflow
1. Check if `d` (subtotal ≥ CNY 200) is true.  
2. If `d` is true, check if `e` (store-brand item) is true.  
3. [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion]  
4. If both conditions are true, apply the promotion. Otherwise, proceed to next conditions.  

## Verification
- Confirm the subtotal meets the threshold (≥ CNY 200).  
- Verify the order includes a store-brand item.  

## Constraints / Guardrails
- Only applies to orders with both `d` and `e` true.  
- Does not override higher-priority conditions (e.g., "Double points" for members).  

## Output
"CNY 20 off" promotion applied when both `d` and `e` are true.
