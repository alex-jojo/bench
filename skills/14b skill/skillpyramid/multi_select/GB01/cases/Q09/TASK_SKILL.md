# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Use conditional inclusion rules for items c, e, f based on order attributes
2. Include a (Tea) and b (Cookies) when first_order and member are both true
3. Include d (Tasting sample) when gift_wrap is true
4. Exclude x (Brand sticker) and y (Coaster) under all conditions
5. Seal only when all required items are present with no duplicates

## Retrieved Lessons
- Conditional item inclusion for c (Birthday card) when birthday is true
- Inclusion of e (Decorative ribbon) when gift_wrap is true
- Inclusion of f (Extra cushioning pad) when courier is true
- Inclusion of a (Tea) and b (Cookies) when first_order and member are both true
- Explicit exclusion of x (Brand sticker) under all conditions

## Execution Checklist
1. Confirm order attributes: birthday=true, member=true, first_order=true, gift_wrap=true, courier=true
2. Pack items based on attributes:
   - Pack a (Tea) and b (Cookies) for first_order=true and member=true
   - Pack c (Birthday card) for birthday=true
   - Pack d (Tasting sample) for gift_wrap=true
   - Pack e (Decorative ribbon) for gift_wrap=true
   - Pack f (Extra cushioning pad) for courier=true
3. Verify no unneeded items are included (x, y, or duplicates)
4. Seal the box when all required items are present

## Cautions
- Never assume item requirements based on item names alone
- Strictly follow packing policy rules for conditional inclusion
- Avoid including unneeded items like x (Brand sticker) or y (Coaster)
- Ensure exactly one unit of each required item is packed
- Do not include items not governed by the current order attributes

Current observations and environment feedback always override this skill.