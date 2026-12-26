---
name: multi-select-gb09-r20
description: |
  Skill: Gift Box Packing Policy (Profile-28) with reused cushioning logic
---

# Gift Box Packing Policy (Profile-28)

## Purpose
Pack items according to customer profile rules while reusing standardized cushioning logic for courier delivery.

## When to Use
When processing orders with `first_order` or `gift_wrap` attributes, and when courier delivery is required.

## Inputs / Expected Context
- Order attributes: `first_order`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), f (Extra cushioning pad), y (Coaster)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `first_order` is true.
2. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: adds item f]
3. Do not pack **y (Coaster)**.
4. Seal the box only after all required items are added.

## Verification
- Confirm **a** and **b** are present when `first_order`=true.
- Confirm **f** is present when `courier`=true (via reuse).
- Ensure **y** is never included.

## Constraints / Guardrails
- Does not handle birthday-specific items (c, d) or decorative elements (e, x).
- Assumes `courier` flag is explicitly provided in order context.
- Does not validate or modify other packing rules beyond those specified.

## Output
- Box containing: a, b (if first_order=true), f (if courier=true)
- No inclusion of y (Coaster)
