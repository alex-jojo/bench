# Gift Box Packing Based on Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on the customer's profile attributes (member, courier) and order attributes (birthday, first_order, gift_wrap).

## Possible Strategies
1. Identify required items based on profile and order attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming all required items are present and no extras are included.

## Retrieved Lessons
- **"gift-packing-based-on-order-attributes"**: Use order attributes to determine required items. Member status requires a, b, d, x; courier status requires f.
- **"multi-select-gb09-r02"**: Pack a, b, d when first_order and member are true. However, first_order is false in this profile, so member status alone determines a, b, d, x.

## Execution Checklist
1. Pack item `a` (Tea) - Required by member status.
2. Pack item `b` (Cookies) - Required by member status.
3. Pack item `d` (Tasting sample) - Required by member status.
4. Pack item `x` (Brand sticker) - Required by member status.
5. Pack item `f` (Extra cushioning pad) - Required by courier status.
6. Seal the box after confirming exactly one unit of each required item is present.

## Cautions
- Do not pack items not required by the current profile (e.g., e, c, y).
- Ensure no extra items are included; each item must be required by at most two attributes.
- Verify that all required items are packed based on attribute combinations.
- Current observations and environment feedback always override this skill.