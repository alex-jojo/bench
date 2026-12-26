---
name: multi-select-gb12-r05
description: |
  Provisional Skill for Gift Box Packing (Profile-06) with attribute-based inclusion checks
---

# Provisional Skill for Gift Box Packing (Profile-06)

## Purpose
Pack a gift box for a specific customer profile using attribute-based inclusion rules and strict sealing validation.

## When to Use
When the order attributes are:
- `birthday`: false
- `member`: true
- `first_order`: true
- `gift_wrap`: false
- `courier`: false

## Inputs / Expected Context
- Order attributes matching the above profile
- Shelf items available for packing

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes match | provides: item inclusion and sealing validation]
   - Evaluate order attributes to determine required items:
     - Include `a` (Tea) and `b` (Cookies) if `first_order` is true
     - Include `d` (Tasting sample) if `first_order` is true and `courier` is true
     - Exclude `c` (Birthday card), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster) as they are not required for this profile
2. Pack one unit of each required item using `pack(item)`
3. Seal the box only when all required items are present and no extras exist using `seal()`

## Verification
- Confirm all required items (`a`, `b`) are included based on attribute checks
- Ensure no unneeded items are present in the box
- Validate that `seal()` is called only when the box contains exactly one unit of each required item

## Constraints / Guardrails
- Items not covered by attribute rules must not be included
- Packing unneeded items invalidates the box
- Sealing must occur only after all required items are included and no extras exist

## Output
A sealed box containing exactly one unit of `a` (Tea) and `b` (Cookies) with no unneeded items.
