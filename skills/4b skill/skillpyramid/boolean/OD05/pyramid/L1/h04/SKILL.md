---
name: OD-od05-h04
description: |
  Applies "Free shipping" promotion when the order is placed on Saturday (f = true) by delegating to the free-shipping-on-weekend skill.
---

# OD-od05-h04

## Purpose
Applies "Free shipping" promotion for Saturday orders by reusing the free-shipping-on-weekend skill.

## When to Use
When the order is placed on Saturday (f = true).

## Inputs / Expected Context
- f: Order placed on Saturday (true/false)

## Workflow
1. Check if the order day is Saturday (f = true).
2. [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping]

## Verification
Confirm the order day is Saturday (f = true) to ensure "Free shipping" is applied via the delegated skill.

## Constraints / Guardrails
- Only applies to Saturday orders; does not conflict with other promotions.
- Assumes f is correctly evaluated as true for Saturday.

## Output
"Free shipping" promotion applied when the order is placed on Saturday.
