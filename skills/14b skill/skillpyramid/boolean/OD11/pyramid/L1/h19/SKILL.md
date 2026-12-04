---
name: OD-od11-h19
description: |
  **Skill:**
---

**Skill:**  
When a customer has no prior orders (a), is a Member (b), and placed the order via the app (c), the promotion is **"Double points"**. This combination of facts (a ∧ b ∧ c) triggers the first condition, overriding other possibilities.  

**Evidence:**  
- Trajectory H19 confirms that a, b, and c are true, but "Free shipping" was incorrectly selected.  
- The subtotal (CNY 86) and order day (Wednesday) rule out conditions requiring d or f.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., whether "Double points" is the first condition) is inferred but not explicitly stated in the task definition.  
- Other conditions (e.g., involving e or d) remain untested in this case.  

**Guidance for Future Cases:**  
Prioritize checking if a ∧ b ∧ c are true first. If so, apply "Double points" unless contradicted by explicit rules. Avoid assuming "Free shipping" without verifying f (weekend order).

# Check for Double Points Promotion

## Purpose
Determine if the "Double points" promotion applies based on the customer's first order status, membership, and app usage

## When to Use
When evaluating promotion eligibility for orders where a ∧ b ∧ c are true

## Inputs / Expected Context
- Customer order history (a)
- Membership status (b)
- Order placement channel (c)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating promotion conditions | provides: merchandise subtotal threshold check]

## Workflow
1. Verify if the customer has no prior completed orders (a)
2. Confirm the customer is a Member (b)
3. Check if the order was placed through the app (c)
4. If all three conditions are true, apply "Double points" promotion
5. If any of a, b, or c are false, proceed to evaluate other promotion conditions in order

## Verification
Confirm a, b, and c are correctly evaluated and that "Double points" is applied only when all three are true

## Constraints / Guardrails
- This check only applies to the "Double points" promotion
- Does not consider other factors like merchandise subtotal (d) or weekend orders (f) in this specific condition
- Must be evaluated before other promotion conditions as per task definition

## Output
"Double points" promotion label if a ∧ b ∧ c are true, otherwise proceed to next condition evaluation
