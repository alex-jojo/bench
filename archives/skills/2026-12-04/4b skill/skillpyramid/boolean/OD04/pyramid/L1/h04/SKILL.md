---
name: OD-od04-h04
description: |
  **Skill:**
---

**Skill:**  
If the customer's first order (a) is true, apply "Double points". If not, check membership (b) and subtotal (d) to apply "Double points".

**Observations:**  
- The customer is a "Member" (b = true).  
- The merchandise subtotal is 218 CNY (d = true).  
- The first condition (a) is false, so check membership (b) and subtotal (d).  
- The order includes a store-brand item (e = true), but this fact is not tied to any tested condition.  
- The order was placed on Wednesday (f = false), so Saturday/Sunday conditions are irrelevant here.  

**Instance-Specific Guidance:**  
Check the customer's first order status (a) first using [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points"]. If this applies, use "Double points". If not, evaluate membership (b) and subtotal (d) to apply "Double points".

**Label:** "Double points" (confirmed correct via feedback).

# OD-od04-h04

## Purpose
Applies "Double points" promotion based on first-order status or membership/subtotal criteria.

## When to Use
When the customer's first order status (a) is true, or when membership (b) and subtotal (d) are both true.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status (true/false)
- d: Merchandise subtotal (true/false)
- Other facts (e, f) are used in subsequent conditions if needed.

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points"].
2. If "Double points" is applied, finalize the promotion.
3. If not, check if membership (b) and subtotal (d) are both true.
4. If both are true, apply "Double points".
5. If none apply, delegate to other promotions.

## Verification
Confirm the promotion is "Double points" when a is true or when b and d are both true. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies "Double points" when a is true or when b and d are both true.
- Delegates to other promotions if neither condition is met.
- Does not evaluate store-brand item (e) or day of week (f) unless required by other conditions.

## Output
"Double points" if a is true or b and d are both true; otherwise, delegates to other promotions.
