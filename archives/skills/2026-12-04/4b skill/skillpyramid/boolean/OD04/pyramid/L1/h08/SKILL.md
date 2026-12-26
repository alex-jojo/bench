---
name: OD-od04-h08
description: |
  Determines promotion based on customer's first order status and membership.
---

# OD-od04-h08

## Purpose
Applies "Double points" promotion if the customer is a Member (fact b) after checking first order status (a).

## When to Use
When the customer is a Member (fact b) and the first order status (a) is false, or when no other conditions override this.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status (Member/Regular customer)
- Other facts (c, d, e, f) are used in subsequent conditions if this fails.

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
2. If FIRST_ORDER_PROMOTION returns "Double points", apply it.
3. If a is false, check membership status (b). If b is true, apply "Double points".
4. If neither a nor b apply, delegate to subsequent conditions for "CNY 20 off" or "Free shipping".

## Verification
Confirm "Double points" is applied when b is true and a is false. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies "Double points" if a is false and b is true.
- Delegates to other skills for remaining conditions.
- Prioritizes first order status (a) over membership (b) as per shared logic.

## Output
"Double points" if a is false and b is true; otherwise, delegates to other promotions.
