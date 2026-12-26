# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, courier, member) and fixed store policy, then pack and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Use conditional-item-inclusion to add items based on order attributes
2. Check for profile-specific rules (e.g., member status with first_order)
3. Avoid items not governed by current attributes
4. Seal only when all required items are present

## Retrieved Lessons
- conditional-item-inclusion: Add c (Birthday card) when birthday is true, e (Decorative ribbon) when gift_wrap is true, and f (Extra cushioning pad) when courier is true
- multi-select-gb01-r12: Add a (Tea) and b (Cookies) only when first_order and member are both true
- multi-select-gb01-r18: Avoid adding a/b unless explicitly confirmed by examples

## Execution Checklist
1. Confirm order attributes: birthday=true, courier=true, member=true, first_order=false, gift_wrap=false
2. Use conditional-item-inclusion to pack:
   - c (Birthday card) for birthday=true
   - f (Extra cushioning pad) for courier=true
3. Do not pack a (Tea) or b (Cookies) since first_order=false
4. Do not pack e (Decorative ribbon) since gift_wrap=false
5. Do not pack d, x, y as they are not governed by current attributes
6. Seal the box when exactly one unit of c and f are present with no extraneous items

## Cautions
- Do not assume item inclusion based on name matching attributes (e.g., "member" does not directly require any item)
- Verify item requirements against all applicable attributes
- Avoid adding items not explicitly required by current attributes
- Do not override established rules for items not governed by these conditions

Current observations and environment feedback always override this skill.