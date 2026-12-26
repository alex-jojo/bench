# Gift Box Attribute Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
Use attribute-based inclusion checks to determine required items, then seal the box with exactly one unit of each required item.

## Retrieved Lessons
- **attribute-based-item-inclusion-checks-and-sealing**: Strict sealing validation process requires exactly one unit of required items with no extras. Includes e (Decorative ribbon) when gift_wrap is true.
- **multi-select-gb12-r09**: Attribute-based inclusion checks confirm that gift_wrap=true triggers inclusion of e (Decorative ribbon).

## Execution Checklist
1. Evaluate order attributes to determine required items:
   - Include `e` (Decorative ribbon) if `gift_wrap` is true (current attribute: true)
   - Exclude all other items as no other attributes (birthday, member, first_order, courier) are true
2. Pack one unit of each required item using `pack(item)`
3. Ensure no unneeded items are included in the box
4. Seal the box only when all required items are present and no extras exist using `seal()`

## Cautions
- Do not assume item requirements based on names alone; always verify against attributes.
- Ensure no extra copies are packed.
- Only seal when all required items are included.
- Current observations and environment feedback always override this skill.