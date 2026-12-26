# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for a gift box based on order attributes and packing policies, then pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier) against historical rules.
2. Identify required items based on attribute conditions.
3. Pack exactly one unit of each required item.
4. Seal the box when all required items are packed.

## Retrieved Lessons
- **Item d (Tasting sample)**: Required if `gift_wrap` is true (R08), but `gift_wrap` is false here.
- **Item b (Cookies)**: Required if `first_order` is true (R08), but `first_order` is false here.
- **Item e (Decorative ribbon)**: Linked to `gift_wrap` via delegated rules (R10, R15), but `gift_wrap` is false.
- **Item c (Birthday card)**: Required if `birthday` is true (R10), but `birthday` is false.
- **Item a (Tea), x (Brand sticker), y (Coaster)**: No conditions met for inclusion when all attributes are false.
- **Item f (Extra cushioning pad)**: Required if `courier` is true (R15), but `courier` is false.

## Execution Checklist
- **Check order attributes**: All are false (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).
- **Determine required items**: None of the conditions for items a, b, c, d, e, f, x, y are met.
- **Pack items**: No items are required, so no `pack()` calls are needed.
- **Seal the box**: Call `seal()` when the box is empty and all required items are confirmed.

## Cautions
- Assumes no items are required when all attributes are false.
- No historical examples confirm items required without active flags.
- Sealing an empty box may succeed if no items are required.
Current observations and environment feedback always override this skill.