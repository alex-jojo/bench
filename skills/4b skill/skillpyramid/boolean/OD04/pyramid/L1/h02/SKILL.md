---
name: OD-od04-h02
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The first condition checks if the customer is a first-order (a) **and** the subtotal is ≥ CNY 200 (d). If both are true, the promotion is "CNY 20 off". If not, the second condition checks if the customer is a member (b) **or** the order includes a store-brand item (e). If either is true, the promotion is "Double points". If not, the third condition checks if the order was placed via the app (c) **or** on a weekend (f). If either is true, the promotion is "Free shipping". If none apply, the default is "No promotion".  

**Unresolved Alternative:**  
The conditions could also involve combinations like "d OR a" for the first condition, but the example confirms that "a AND d" is the correct trigger for "CNY 20 off".  

**Instance-Specific Guidance:**  
- Prioritize checking the first condition (a AND d) first.  
- If the first condition fails, evaluate the second (b OR e).  
- If the second fails, evaluate the third (c OR f).  
- If all fail, default to "No promotion".  

**Label:**  
["CNY 20 off"] (confirmed correct for this instance).

# OD-od04-h02

## Purpose
Determine the applicable promotion based on customer order conditions.

## When to Use
When evaluating promotions for an order, starting with the first-order condition (a AND d) for "CNY 20 off", then checking membership (b) or store-brand item (e) for "Double points", followed by app usage (c) or weekend (f) for "Free shipping", and defaulting to "No promotion" if none apply.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: Order placed via app
- d: Subtotal ≥ CNY 200
- e: Order includes store-brand item
- f: Order placed on Saturday or Sunday

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points"]  
   Check if the customer's first order (a) is true. If so, apply "Double points" promotion.  
2. If the above condition fails, check if the customer is a member (b) **or** the order includes a store-brand item (e). If either is true, apply "Double points".  
3. If the above condition fails, check if the order was placed via the app (c) **or** on a weekend (f). If either is true, apply "Free shipping".  
4. If none of the conditions apply, default to "No promotion".

## Verification
Confirm the promotion is "Double points" when a is true. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies "Double points" when a is true; does not evaluate other conditions if a is true.
- Delegates to other skills for remaining conditions if a is false.
- Prioritizes checking the first-order condition (a) first, as per the shared part.

## Output
"Double points" if a is true; otherwise, "CNY 20 off", "Free shipping", or "No promotion" based on subsequent conditions.
