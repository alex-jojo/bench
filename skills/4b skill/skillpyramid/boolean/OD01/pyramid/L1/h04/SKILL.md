---
name: OD-od01-h04
description: |
  **Skill:**
---

**Skill:**  
If the customer is a "Member" (b) and the merchandise subtotal is at least CNY 200 (d), the promotion is **"Double points"**. This applies when both conditions are true, and no other condition (e.g., store-brand item or Saturday order) overrides it.  

**Unresolved Alternatives:**  
- Could the "store-brand item" (e) or "Saturday order" (f) also trigger "Double points" in other scenarios?  
- Are there cases where "CNY 20 off" or "Free shipping" might apply despite the first condition being true?  

**Instance-Specific Guidance:**  
In this case, the customer is a Member (b) and the subtotal is 218 CNY (d), satisfying the first condition. The promotion "Double points" is correctly applied. The store-brand item (e) and Saturday (f) are not part of the first condition but are used in other conditions (e.g., "CNY 20 off" or "Free shipping").  

**Supporting Trajectory ID:** H04.

# Double Points for First Order via App

## Purpose
Provides double points promotion when a customer places their first order through the app.

## When to Use
When the customer's order is their first (a = true) and the order was placed through the app (c = true).

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)

## Workflow
1. Check if the order is a first order (a) and placed via the app (c).  
   [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points promotion]  
2. If the above condition is true, delegate to the shared skill.  
3. Else, check if the customer is a Member (b) and the merchandise subtotal is at least CNY 200 (d).  
   If both conditions are true, apply "Double points" promotion.  
4. If either condition is false, delegate to other promotion rules.

## Verification
Confirm the promotion by checking the first order status (a) and app usage (c) in the order details.

## Constraints / Guardrails
- Only applies when both a and c are true (via shared skill) or b and d are true.  
- Does not override other promotion rules if they are also applicable.  
- Assumes the order context includes the a, b, c, and d facts.

## Output
"Double points" promotion applied when a first order is placed via the app or when the customer is a Member with a subtotal of at least CNY 200.
