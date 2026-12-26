---
name: OD-od09-h03
description: |
  The customer's order meets the conditions for "CNY 20 off". Here's the reasoning:
---

The customer's order meets the conditions for "CNY 20 off". Here's the reasoning: 

1. **Facts in the order**:  
   - First order (`a` = true).  
   - Regular customer (`b` = false).  
   - Ordered via app (`c` = true).  
   - Subtotal ≥ CNY 200 (`d` = true).  
   - Includes store-brand item (`e` = true).  
   - Placed on Saturday (`f` = true).  

2. **Conditions evaluated**:  
   - **Condition 1**: `a (first order) AND c (app) AND d (subtotal ≥ 200)` → **true** (all three facts are true).  
   - **Condition 2**: `e (store-brand) AND f (Saturday)` → **true** (but evaluated **after** Condition 1).  
   - **Condition 3**: `b (member)` → **false** (since membership is "Regular customer").  

   The first true condition is **Condition 1**, which triggers the promotion associated with it.  

3. **Promotion mapping**:  
   - If Condition 1 corresponds to **"CNY 20 off"**, this is the correct label.  
   - The submitted label ("Free shipping") was incorrect, confirming that the promotion is **not** "Free shipping".  

4. **Unresolved alternatives**:  
   - The promotion for Condition 1 could also be "Double points" or "No promotion" if the conditions are structured differently. However, the presence of a subtotal ≥ 200 and app usage strongly aligns with **"CNY 20 off"** as a standard discount for such scenarios.  

**Skill**:  
The promotion is determined by the first true condition. If the first condition includes `a (first order)`, `c (app)`, and `d (subtotal ≥ 200)`, the promotion is **"CNY 20 off"**.  

**Instance-specific guidance**:  
- Prioritize conditions involving `a`, `c`, and `d` (first order, app, subtotal) as they are most likely to trigger "CNY 20 off".  
- "Free shipping" is only applicable if the first true condition involves `f (Saturday)` or other untested factors.

# Double Points Membership First Condition

## Purpose
Determines "Double points" promotion when the customer is a member (b = true) and this condition is the first true in the evaluation sequence.

## When to Use
When evaluating promotions, check if the membership status (b) is true and is the first valid condition in the sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a (first order) AND c (app) AND d (subtotal ≥ 200) | provides: "CNY 20 off"]
2. If the above condition is not met, check if `a (first order) AND c (app) AND d (subtotal ≥ 200)` → **true** (all three facts are true).
3. If Condition 1 is true, apply "CNY 20 off".
4. If Condition 1 is false, check if `e (store-brand) AND f (Saturday)` → **true** (but evaluated after Condition 1).
5. If Condition 2 is true, apply "CNY 20 off".
6. If all conditions are false, apply "No promotion".

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- b = false (membership is "Regular customer")
- Condition 1 is evaluated first and is true

## Constraints / Guardrails
- Only applies when b = false (membership is "Regular customer")
- Overrides other promotions if Condition 1 is true
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when membership status is true and is the first true condition in the sequence.
