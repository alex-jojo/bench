# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (birthday, member, first_order, gift_wrap, courier) and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine inclusion.
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are packed once and no extras are present.

## Retrieved Lessons
- **member** and **first_order** true → pack **a (Tea)** and **b (Cookies)**.
- **birthday** true → pack **c (Birthday card)**.
- **member** true → pack **x (Brand sticker)**.
- **gift_wrap** false → no additional items required.
- **courier** false → no additional items required.

## Execution Checklist
1. Check order attributes: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false.
2. Pack **a (Tea)** (required by member and first_order).
3. Pack **b (Cookies)** (required by first_order).
4. Pack **c (Birthday card)** (required by birthday).
5. Pack **x (Brand sticker)** (required by member).
6. Confirm box contains exactly one unit of each required item (a, b, c, x).
7. Seal the box when all required items are present once and no extras.

## Cautions
- Avoid over-packing or under-packing based on attribute overlaps.
- Ensure items are only packed if they match the required attributes.
- Current observations and environment feedback always override this skill.