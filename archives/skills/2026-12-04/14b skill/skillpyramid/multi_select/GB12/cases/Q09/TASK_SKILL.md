# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, courier, first_order, gift_wrap, member) and pack exactly one unit of each required item.

## Possible Strategies
Evaluate shelf items against order attributes using predefined inclusion rules:
1. Pack items a (Tea), b (Cookies), d (Tasting sample) when first_order is true
2. Pack item f (Extra cushioning pad) when courier is true
3. Pack item c (Birthday card) when birthday is true
4. Pack item e (Decorative ribbon) when gift_wrap is true
5. Pack item x (Brand sticker) when member is true

## Retrieved Lessons
- Birthday card (c) is included when birthday is true (multi-select-gb12-r03, r07, r19, r20)
- Tasting sample (d) is included when first_order is true (multi-select-gb12-r03, r07, r08)
- Extra cushioning pad (f) is included when courier is true (multi-select-gb12-r03, r08, r20)
- Decorative ribbon (e) is included when gift_wrap is true (multi-select-gb12-r20)
- Brand sticker (x) is included when member is true (multi-select-gb12-r20)

## Execution Checklist
1. Confirm order attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
2. Pack items a, b, d (first_order=true)
3. Pack item f (courier=true)
4. Pack item c (birthday=true)
5. Pack item e (gift_wrap=true)
6. Pack item x (member=true)
7. Verify box contains exactly one unit of a, b, d, f, c, e, x
8. Seal box only when all required items are present and no extraneous items exist

## Cautions
- Must strictly adhere to "exactly one unit" constraint for required items
- Incorrect item inclusion/omission invalidates the box
- Sealing must occur only after all required items are packed
- Never include items not specified by the packing policy (e.g., y, g, h, etc.)
- Verify all order attributes are correctly interpreted before packing

Current observations and environment feedback always override this skill.