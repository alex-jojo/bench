---
name: OD-od01-h10
description: |
  Applies "Double points" promotion when a customer is a first-order (a) and a Member (b), using the shared atomic skill for double points promotions.
---

# Double Points for First Order and Membership

## Purpose
Applies "Double points" promotion when a customer is a first-order (a) and a Member (b), leveraging the shared atomic skill for double points promotions.

## When to Use
When the customer is a first-order (a = true) and a Member (b = true).

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)

## Workflow
1. Check if the customer is a first-order (a) and a Member (b).
2. [reuse skill: double-points-first-order-app | when: a and c | provides: "Double points" promotion]
3. If the shared skill confirms the promotion, apply "Double points".
4. If the shared skill does not apply, evaluate subsequent conditions.

## Verification
Confirm the promotion by checking the first-order status (a) and membership (b) in the order details.

## Constraints / Guardrails
- Only applies when both a and b are true.
- Does not override other promotion rules if they are also applicable.
- Assumes the order context includes the a and b facts.

## Output
"Double points" promotion applied when a first-order customer is a Member.
