---
name: OD-od01-h05
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The promotion is determined by the first true condition among three checks:  
1. **"a OR b" (first order or member status)** → "Double points"  
2. **"c OR d" (app order or subtotal ≥ CNY 200)** → "CNY 20 off"  
3. **"e OR f" (store-brand item or weekend order)** → "Free shipping"  
If none apply, the default is "No promotion".  

**Tested Possibility:**  
In the example, the order met **d (subtotal ≥ CNY 200)**, triggering the second condition and applying "CNY 20 off".  

**Untested Possibility:**  
The first condition ("a OR b") was false (not a first order, not a member), and the third condition ("e OR f") was false (no store-brand item, not a weekend order). Thus, the example confirms the second condition's validity but does not rule out other scenarios (e.g., if **c** were true).  

**Instance-Specific Guidance:**  
- If **d** is true, prioritize "CNY 20 off" unless overridden by earlier conditions.  
- Ensure all six facts are accounted for in conditions (e.g., **a, b, c, e, f** are used in other conditions).  
- Unresolved: Whether **c** (app order) alone could also trigger "CNY 20 off" in other cases.  

**Markdown Skill:**  
```markdown  
If (a OR b) is true → "Double points";  
if (c OR d) is true → "CNY 20 off";  
if (e OR f) is true → "Free shipping";  
else → "No promotion".  
```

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
2. If both conditions are true, apply "Double points" promotion.
3. If either condition is false, delegate to other promotion rules.

## Verification
Confirm the promotion by checking the first order status (a) and app usage (c) in the order details.

## Constraints / Guardrails
- Only applies when both a and c are true.
- Does not override other promotion rules if they are also applicable.
- Assumes the order context includes the a and c facts.

## Output
"Double points" promotion applied when a first order is placed via the app.

# OD-od01-h05 Rewritten

## Purpose
Applies promotion rules based on order conditions, with delegation to specific promotions when applicable.

## When to Use
When evaluating order conditions to determine the applicable promotion.

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item (true/false)
- f: Weekend order (true/false)

## Workflow
1. Check if **"a OR b"** is true → apply "Double points" promotion.
2. If not, check if **"c OR d"** is true → apply "CNY 20 off" promotion.
3. If not, check if **"e OR f"** is true → apply "Free shipping" promotion.
4. If none apply, apply "No promotion".

[reuse skill: double-points-first-order-app | when: a and c | provides: Double points]

## Verification
Confirm the promotion by checking the first order status (a) and app usage (c) in the order details.

## Constraints / Guardrails
- Delegates to "double-points-first-order-app" only when **a and c** are true.
- Follows the order of conditions as defined in the original skill.
- Assumes the order context includes all six facts (a, b, c, d, e, f).

## Output
Applies the first applicable promotion based on the order conditions, with delegation to the "double-points-first-order-app" skill when **a and c** are true.
