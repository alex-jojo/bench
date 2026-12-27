---
name: OD-od09-h05
description: |
  Evaluates order conditions to determine the applicable promotion, delegating to a specialized skill for first-order app users.
---

# OD-od09-h05: Order Promotion Decision

## Purpose  
Determine the applicable promotion based on order conditions, delegating to a specialized skill for first-order app users.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- No other conditions are prioritized over this combination.  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- Other facts (b, d, e, f) are irrelevant for this condition.  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points]  
2. If the above condition is not met, check other conditions (d, e, f) in order.  

## Verification  
- Confirm that `a` and `c` are both true in the order context.  
- Ensure no higher-priority conditions (e.g., subtotal or store-brand item) override this rule.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app, or other promotions as determined by subsequent conditions.
