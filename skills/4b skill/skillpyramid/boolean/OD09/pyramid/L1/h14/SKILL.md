---
name: OD-od09-h14
description: |
  **Skill:**
---

**Skill:**  
If the order has a merchandise subtotal of at least CNY 200 **and** includes a store-brand item, the promotion is **"CNY 20 off"**.  

**Observations:**  
- The order meets **d (subtotal ≥ CNY 200)** and **e (store-brand item)**, triggering the "CNY 20 off" promotion.  
- The first condition checked (likely **d AND e**) is true, making it the applicable rule.  

**Untested Possibility:**  
Could the promotion be "CNY 20 off" if only **d** is true (subtotal ≥ CNY 200) and the order is placed on **Saturday** (f)? The feedback confirms "CNY 20 off" here, but this scenario is not ruled out.  

**Instance-Specific Guidance:**  
Check if **d** and **e** are both true first. If so, apply "CNY 20 off". Otherwise, proceed to other conditions.  

**Unresolved Alternative:**  
The promotion could also depend on **f (Saturday)** or **b (membership)**, but the given example confirms "CNY 20 off" via **d AND e**.

# Double Points for First Order via App  

## Purpose  
Identify and apply the "CNY 20 off" promotion based on subtotal and store-brand item conditions, after checking higher-priority promotions.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- No other conditions are prioritized over this combination.  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- `d`: Subtotal ≥ CNY 200  
- `e`: Store-brand item  
- `f`: Order day (Saturday/Sunday)  
- `b`: Membership status  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points]. If true, apply "Double points" promotion.  
2. Else, check if **d** (subtotal ≥ CNY 200) and **e** (store-brand item) are both true. If so, apply "CNY 20 off".  
3. Else, proceed to other conditions (e.g., f or b).  

## Verification  
- Confirm that `a` and `c` are both true in the order context.  
- Ensure no higher-priority conditions (e.g., subtotal or store-brand item) override this rule.  
- Verify that **d AND e** is checked after the "Double points" promotion.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c` or `d AND e`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app. "CNY 20 off" applied when subtotal ≥ CNY 200 and includes a store-brand item.
