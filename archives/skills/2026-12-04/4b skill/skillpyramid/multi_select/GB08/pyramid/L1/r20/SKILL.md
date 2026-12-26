---
name: multi-select-gb08-r20
description: |
  When to use multi-select-gb08-r20.
---

# Gift Packing for Member First Order with Courier Delivery

## Purpose
Provides a reusable operation to pack essential items for member first orders with courier delivery.

## When to Use
When `member` is true, `first_order` is true, and `courier` is true.

## Inputs / Expected Context
- Current order attributes, including `member`, `first_order`, and `courier` statuses.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]
2. Seal the box only after confirming the box contains exactly one unit of each required item (a, b, f) and no others.

## Verification
Check that the box contains exactly one unit of a, b, and f with no extras.

## Constraints / Guardrails
- Only applicable when `courier` is true.
- Does not handle other conditions like `birthday` or `gift_wrap`.

## Output
A sealed box containing one unit each of a (Tea), b (Cookies), and f (Extra cushioning pad).
