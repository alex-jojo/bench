---
name: multi-select-gb12-r18
description: |
  Gift-packing skill using attribute-based inclusion rules
---

# Attribute-Driven Gift Packing with Reuse

## Purpose
Pack gift boxes by delegating attribute-based item inclusion and sealing validation to a lower-level atomic skill.

## When to Use
When processing gift orders with attributes like `birthday`, `member`, `first_order`, `gift_wrap`, or `courier` that determine required items.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with predefined inclusion rules based on attributes

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes are known | provides: item inclusion and sealing validation]
2. Confirm the sealed box contains exactly one unit of every required item with no extras

## Verification
- The reuse reference must be called before sealing
- The final box must match the expected items from the attribute-based rules
- No unneeded items should be present in the box

## Constraints / Guardrails
- Only use the reuse reference when order attributes are fully known
- Do not manually add or remove items after the reuse reference is called
- Sealing must occur only after the reuse reference completes successfully

## Output
A sealed gift box containing exactly one unit of every required item based on order attributes, with no unneeded items included.
