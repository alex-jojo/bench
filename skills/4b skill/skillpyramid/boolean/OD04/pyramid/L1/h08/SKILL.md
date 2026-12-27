---
name: OD-od04-h08
description: |
  **Skill:**
---

**Skill:**  
Applies "Double points" promotion if the customer is a first-time orderer (a) or if the customer is a Member (b) and the order includes a store-brand item (e).  

**Observations:**  
- The order has **b (Member)** and **e (store-brand item)** as true.  
- The first condition (likely **a** or **b AND e**) is true, triggering "Double points".  
- Other facts (c, d, f) are false and not used in this case.  

**Unresolved Alternatives:**  
- Could the first condition be **a (first-time order)**, leading to "Double points"?  
- Could the first condition involve **d (subtotal ≥ 200)** or **f (Saturday/Sunday)**, but in this case, those are false.  

**Instance-Specific Guidance:**  
Check if **a (first-time order)** is true. If yes, apply "Double points" via the check-first-order-for-double-points skill. Otherwise, check if **b (Member)** and **e (store-brand item)** are both true. If so, apply "Double points".  

# Check First Order for Double Points

## Purpose
Identifies if the customer is a first-time orderer or meets the Member + store-brand item condition and applies the "Double points" promotion.

## When to Use
When the customer's order is a first-time order (a = true) or meets the Member (b) and store-brand item (e) criteria.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Boolean indicating if the customer is a Member.
- `e`: Boolean indicating if the order includes a store-brand item.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: Double points promotion]
2. If `a` is false, check if `b` and `e` are both true. If so, apply "Double points".
3. If neither condition is met, delegate to other conditions or default.

## Verification
Confirm the promotion is "Double points" when `a` is true or `b` and `e` are both true. Validate that no other conditions override this in the store's logic.

## Constraints / Guardrails
- Only applicable when `a` is true or `b` and `e` are both true.
- Does not consider other conditions (c, d, f) as they are handled by separate skills.

## Output
"Double points" promotion if the customer is a first-time orderer or meets the Member + store-brand item condition.
