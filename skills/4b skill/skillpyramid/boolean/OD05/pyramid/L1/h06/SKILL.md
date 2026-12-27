---
name: OD-od05-h06
description: |
  Applies "Double points" promotion when a, b, c are true; otherwise checks for weekend (f) to apply "Free shipping".
---

# Double Points for First-Order Members via App

## Purpose
Applies "Double points" promotion for first-order members who placed orders through the app. If no conditions are met, checks for weekend orders to apply "Free shipping".

## When to Use
When the customer is a first-order user (a = true), a member (b = true), and placed the order through the app (c = true). If not, check if the order is on a weekend (f = true).

## Inputs / Expected Context
- a: Customer's first order (true/false)
- b: Membership status as "Member" (true/false)
- c: Order placed through the app (true/false)
- f: Order placed on Saturday or Sunday (true/false)

## Workflow
1. Check if a, b, and c are all true. If so, apply "Double points".
2. If not, check if f is true. If true, apply "Free shipping" by reusing the `free-shipping-on-weekend` skill.
3. If neither condition is met, apply "No promotion".

## Verification
Confirm that a, b, c are true for "Double points", or f is true for "Free shipping". If neither, confirm "No promotion" is applied.

## Constraints / Guardrails
- Only applies "Double points" when a, b, and c are all true.
- "Free shipping" is applied only if f is true and the first condition (a, b, c) is not met.
- Does not conflict with other promotions when conditions are not met.

## Output
"Double points" promotion applied when a, b, c are true. "Free shipping" applied if f is true and a, b, c are not. "No promotion" otherwise.

[reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping"]
