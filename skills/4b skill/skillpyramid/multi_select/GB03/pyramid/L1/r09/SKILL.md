---
name: multi-select-gb03-r09
description: |
  When to use multi-select-gb03-r09.
---

# Gift Packing Based on Order Attributes

## Purpose
A reusable capability to pack items based on order attributes like first_order, gift_wrap, member, and courier.

## When to Use
- When the order has `first_order`, `gift_wrap`, `member`, or `courier` attributes set to true.

## Inputs / Expected Context
- `first_order`: Boolean value indicating if the order is a first purchase.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `member`: Boolean value indicating if the customer is a store member.
- `courier`: Boolean value indicating if courier delivery is selected.
- `birthday`: Boolean value indicating if the order is for a birthday (used for reusing the birthday card skill).

## Workflow
1. Pack items based on the order attributes:
   - If `first_order` is true, pack **a** and **b**.
   - If `gift_wrap` is true, pack **d**, **e**, and **f**.
   - If `member` is true, pack **x**.
   - If `courier` is true, pack **y**.
   - [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]
2. Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of each required item when conditions are met.
- Ensure the box does not contain unneeded items or extra copies.

## Constraints / Guardrails
- Only applies to the specified attributes and does not interfere with other packing rules.
- Assumes no conflicting conditions override the specified rules.
- Does not pack items outside the defined conditions.

## Output
A box containing items packed according to the order attributes, sealed only when all required items are present in one unit each.
