---
name: OD-od09-h18
description: |
  **Skill:**
---

**Skill:**  
If the merchandise subtotal is at least CNY 200 (fact d), the promotion is "CNY 20 off".  

**Observations:**  
- The order meets **d** (subtotal 218 CNY ≥ 200) and **f** (Saturday).  
- The first condition (d) is true, so the promotion is "CNY 20 off".  
- **e** (store-brand item) is false, and **a**, **b**, **c** are used in other conditions or the default.  

**Unresolved Alternatives:**  
- If the first condition is **f** (Saturday), the promotion could be "Free shipping".  
- If the first condition is **a** (first order), the promotion could be "Double points".  

**Instance-Specific Guidance:**  
- Check **d** (subtotal ≥ 200) first. If true, apply "CNY 20 off".  
- If **d** is false, evaluate **f** (Saturday) or **a** (first order) next.  
- **e**, **b**, **c** are used in other conditions but not tested here.  

**Supporting Trajectory ID:** H18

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
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points promotion]  
2. If the above condition is false, check if **d** (subtotal ≥ 200). If true, apply "CNY 20 off".  
3. If **d** is false, check if **f** (Saturday). If true, apply "Free shipping".  
4. If none of the above, apply "No promotion".  

## Verification  
- Confirm that `a` and `c` are both true in the order context.  
- Ensure no higher-priority conditions (e.g., subtotal or store-brand item) override this rule.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app.
