# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the order and seal the box based on the gift wrap attribute.

## Possible Strategies
1. Identify required items based on the order attributes: gift_wrap is true, others are false.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **e (Decorative ribbon)** is required when `gift_wrap` is true.
- **a (Tea)** and **b (Cookies)** are required when `member` and `first_order` are true, but these are false in this profile.
- **c (Birthday card)** is never required when `birthday` is false.
- **d (Tasting sample)** is not required when `courier` is false.
- **f (Extra cushioning pad)** is not required when `first_order` is false.
- **x (Brand sticker)** is not required when `courier` is false.
- **y (Coaster)** is never required.

## Execution Checklist
- Check if `gift_wrap` is true (it is).
- Pack `e` (Decorative ribbon) as it is required when `gift_wrap` is true.
- Ensure no other items are packed (none are required in this profile).
- Call `seal()` once `e` is packed.

## Cautions
- Only pack items explicitly required by the order attributes.
- Do not add extra items or omit required items.
- Sealing is restricted to exact one-unit per required item.
- Current observations and environment feedback always override this skill.