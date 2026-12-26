---
name: attribute-based-item-inclusion-checks-and-sealing
description: |
  Lower-level atomic skill for attribute-driven item inclusion and strict sealing validation
---

# Attribute-Based Item Inclusion and Sealing Validation

## Purpose
Handle item inclusion based on order attributes (e.g., include e when gift_wrap is true) and enforce strict sealing requirements (exactly one unit of required items with no extras).

## When to Use
When packing gift boxes where item inclusion depends on attributes like `birthday`, `member`, `first_order`, `gift_wrap`, or `courier`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. Evaluate order attributes to determine required items:
   - Include `c` (Birthday card) if `birthday` is true
   - Include `e` (Decorative ribbon) if `gift_wrap` is true
   - Include `f` (Extra cushioning pad) if `courier` is true
   - Include `a` (Tea) and `b` (Cookies) if `first_order` is true
   - Include `d` (Tasting sample) if `first_order` is true and `courier` is true
2. Pack one unit of each required item using `pack(item)`
3. Ensure no unneeded items are included in the box
4. Seal the box only when all required items are present and no extras exist using `seal()`

## Verification
- Confirm all required items are included (based on attribute checks)
- Ensure no unneeded items are present in the box
- Validate that `seal()` is called only when the box contains exactly one unit of each required item

## Constraints / Guardrails
- Items not covered by attribute rules must not be included
- Packing unneeded items invalidates the box
- Sealing must occur only after all required items are included and no extras exist

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
