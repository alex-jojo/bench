---
name: conditional-item-inclusion
description: |
  Packs an item if a specified order attribute is true
---

# Conditional Item Inclusion

## Purpose
Packs a specified item if a given order attribute evaluates to true.

## When to Use
- When an item must be included conditionally based on an order attribute.

## Inputs / Expected Context
- `item`: Shelf ID of the item to pack (e.g., "a", "b", "c").
- `attribute`: Order attribute to evaluate (e.g., `birthday`, `gift_wrap`).
- `value`: Boolean value of the attribute (true/false).

## Workflow
1. Check if the specified attribute's value is true.
2. If true, call `pack(item)` to add the item to the box.
3. Do not pack the item if the attribute is false.

## Verification
- Confirm the item is present in the box only when the attribute condition is met.

## Constraints / Guardrails
- Only valid shelf items can be packed.
- Attributes must be one of the defined order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, or `courier`.
- [reuse skill: conditional-item-inclusion | when: attribute condition is true | provides: conditional item packing]

## Output
- The item is added to the box if the attribute condition is satisfied.
