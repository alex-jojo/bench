---
name: multi-select-gb12-r01
description: |
  Gift-Packing Skill for Profile-18 with delegated attribute checks
---

# Gift-Packing Skill for Profile-18

## Purpose
Pack gift boxes for Profile-18 customers by delegating attribute-based item inclusion and sealing validation to a lower-level atomic skill.

## When to Use
When handling orders for Profile-18 customers that require conditional item inclusion based on order attributes like `courier`, `first_order`, and `birthday`.

## Inputs / Expected Context
- Order attributes (`courier`, `first_order`, `birthday`)
- Shelf items with known inclusion rules
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: evaluating order attributes | provides: item inclusion and sealing validation]
   - This skill handles inclusion of:
     - `c` (Birthday card) if `birthday` is true
     - `e` (Decorative ribbon) if `gift_wrap` is true
     - `f` (Extra cushioning pad) if `courier` is true
     - `a` (Tea) and `b` (Cookies) if `first_order` is true
     - `d` (Tasting sample) if `first_order` is true and `courier` is true
   - It ensures the box contains exactly one unit of required items with no extras and seals the box accordingly.

## Verification
- Confirm the box contains all required items based on order attributes.
- Ensure no unneeded items are present.
- Validate that the box is sealed only after all required items are included.

## Constraints / Guardrails
- Items not covered by attribute rules must not be included.
- Packing unneeded items invalidates the box.
- Sealing must occur only after all required items are included and no extras exist.

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
