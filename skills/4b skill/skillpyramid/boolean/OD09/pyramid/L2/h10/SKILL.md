---
name: od-od09-h10
description: |
  **Skill:**
---

**Skill:**  
Applies "Double points" promotion by reusing the membership-first-condition logic.

**Observations:**  
- The order was placed via the app (c = true), which is the first true condition in the sequence (a = false, b = false, c = true).  
- The promotion "Double points" was confirmed as correct in this case.  

**Unresolved Alternatives:**  
- Other conditions (e.g., d = subtotal ≥ 200, f = weekend) may apply in different scenarios, but the example only confirms the mapping for condition c.  
- The default ("No promotion") is only applicable if none of the three conditions are true.  

**Instance-Specific Guidance:**  
- For orders placed via the app, prioritize checking condition c first.  
- If the order includes store-brand items (e) or occurs on weekends (f), those conditions may trigger other promotions, but the example does not clarify their mappings.  

**Note:** This skill is derived from the single example provided and may require further validation with additional data.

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
1. Check if membership status (b) is true.
2. Confirm this condition is the first true in the evaluation sequence (a, b, c, d, e, f).
3. Apply "Double points" promotion if both conditions are met.

## Verification
Confirm the promotion is "Double points" by checking:
- b = true
- This condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies when b = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when membership status is true and is the first true condition in the sequence.

[reuse skill: double-points-membership-first-condition | when: b = true and is first condition | provides: Double points promotion]
