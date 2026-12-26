---
name: multi-select-gb12-r09
description: |
  Skill: Gift Box Packing for Profile-16 (Order Attributes: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`) using attribute-based inclusion checks
---

# Gift Box Packing for Profile-16 (Order Attributes: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`)

## Purpose
Pack a gift box with required items based on order attributes and seal it according to strict validation rules.

## When to Use
When processing an order with attributes: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes are known | provides: item inclusion and sealing validation]
2. Evaluate order attributes to determine required items:
   - Include `a` (Tea) and `b` (Cookies) if `first_order` is true (but in this profile, `first_order=false`)
   - Include `f` (Extra cushioning pad) if `courier` is true (which it is)
   - Exclude `y` (Coaster) as it is not required for this profile
3. Pack one unit of each required item using `pack(item)`
4. Ensure no unneeded items are included in the box
5. Seal the box only when all required items are present and no extras exist using `seal()`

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
