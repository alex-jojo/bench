---
name: OD-od01-h08
description: |
  Applies "Double points" promotion when customer is a Member (b) and order includes a store-brand item (e).
---

# Double Points for Member with Store Brand Item

## Purpose
Applies double points promotion when the customer is a Member (b) and the order includes a store-brand item (e).

## When to Use
When the customer is a Member (b = true) and the order includes a store-brand item (e = true).

## Inputs / Expected Context
- b: Membership status (true/false)
- e: Order includes store-brand item (true/false)

## Workflow
1. Check if the customer is a Member (b) and the order includes a store-brand item (e).
2. [reuse skill: double-points-first-order-app | when: a and c are true | provides: Double points promotion]
3. If both conditions (b and e) are true, apply "Double points" promotion.
4. If either condition is false, delegate to other promotion rules.

## Verification
Confirm the promotion by checking the membership status (b) and store-brand item presence (e) in the order details.

## Constraints / Guardrails
- Only applies when both b and e are true.
- Does not override other promotion rules if they are also applicable.
- Assumes the order context includes the b and e facts.

## Output
"Double points" promotion applied when the customer is a Member (b) and the order includes a store-brand item (e).
