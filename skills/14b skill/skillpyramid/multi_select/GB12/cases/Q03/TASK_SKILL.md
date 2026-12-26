# Attribute-Based Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday=true, member=true, first_order=true) and seal it according to strict validation rules.

## Possible Strategies
Evaluate each shelf item against the current order's attributes using attribute-based inclusion logic. Pack exactly one unit of each required item, then seal the box when all requirements are met.

## Retrieved Lessons
- "attribute-based-item-inclusion-checks-and-sealing" provides atomic logic for attribute-driven item inclusion and strict sealing validation
- "multi-select-gb12-r09" demonstrates handling of birthday, member, and first_order attributes in gift box packing

## Execution Checklist
1. Evaluate order attributes to determine required items:
   - Include item c (Birthday card) when birthday is true
   - Include items a (Tea) and b (Cookies) when first_order is true
   - Exclude items not covered by attribute rules (e.g., f, e, d, x, y)
2. Pack one unit of each required item using `pack(item)`
3. Ensure no unneeded items are included in the box
4. Seal the box only when all required items are present and no extras exist using `seal()`

## Cautions
- Do not assume items are required based solely on matching attribute names
- Must strictly follow the store's fixed packing policy which may not align with intuitive expectations
- Must ensure exactly one unit of each required item is packed, no more and no less

Current observations and environment feedback always override this skill.