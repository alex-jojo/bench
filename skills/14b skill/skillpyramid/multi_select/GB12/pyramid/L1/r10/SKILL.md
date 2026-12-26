---
name: multi-select-gb12-r10
description: |
  Gift-Packing Skill for Profile-17 using attribute-based inclusion
---

# Gift-Packing Skill for Profile-17

## Purpose
Delegate gift box packing to attribute-based item inclusion and sealing validation logic

## When to Use
When processing gift orders for Profile-17 customers where item inclusion depends on order attributes like birthday, courier, or first_order

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
[reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes require item inclusion checks | provides: strict item inclusion and sealing validation]

## Verification
- Confirm the reuse skill has validated all required items based on order attributes
- Ensure the box contains exactly one unit of every required item and no extras
- Validate that `seal()` was called successfully

## Constraints / Guardrails
- Only items covered by attribute rules in the reuse skill may be included
- Packing unneeded items invalidates the box
- Sealing must occur only after all required items are included and no extras exist

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
