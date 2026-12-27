---
name: OD-od09-h03
description: |
  The order meets the following facts:
---

The order meets the following facts:  
- **a (first order)**: True (0 prior orders).  
- **c (placed via app)**: True.  
- **d (subtotal ≥ CNY 200)**: True (218 CNY).  
- **e (store-brand item)**: True.  
- **f (Saturday)**: True.  

**Conditions evaluated**:  
1. **a AND c** → "Double points" (first true condition).  
2. **d AND e** → "CNY 20 off" (not triggered first).  
3. **f** → "Free shipping" (not triggered first).  

**Feedback**: "Free shipping" was incorrect, ruling out the third condition. The first condition (a AND c) is true, so the correct promotion is **"Double points"**.  

**Skill**:  
If the customer is a first-time order placed via the app, apply "Double points".  
**Unresolved alternative**: If the first condition is not met, check "CNY 20 off" (e AND d) or "Free shipping" (f).  
**Instance-specific guidance**: Prioritize "Double points" for first-order app users with subtotal ≥ CNY 200.

# Double Points for First Order via App  

## Purpose  
Identify and apply the "Double points" promotion for first-time orders placed through the app.  

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- No other conditions are prioritized over this combination.  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- Other facts (b, d, e, f) are irrelevant for this condition.  

## Workflow  
[reuse skill: double-points-first-order-app | when: a AND c | provides: Double points]  
1. If either `a` or `c` is false, defer to subsequent conditions.  
2. Check **d AND e** → "CNY 20 off" (not triggered first).  
3. Check **f** → "Free shipping" (not triggered first).  

## Verification  
- Confirm that `a` and `c` are both true in the order context.  
- Ensure no higher-priority conditions (e.g., subtotal or store-brand item) override this rule.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app.
