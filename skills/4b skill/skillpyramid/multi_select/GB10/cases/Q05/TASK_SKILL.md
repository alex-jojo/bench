# Gift Packing Based on Current Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift packing with attribute-based requirements. Pack exactly one unit of each required item based on the current order attributes and seal the box when all required items are present.

## Possible Strategies
1. Evaluate each shelf item against the order attributes (birthday, member, gift_wrap) to determine if it is required.
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required items**: a (Tea), b (Cookies) based on the policy.
- **Conditional requirements**:
  - c (Birthday card) if `birthday` is true.
  - e (Decorative ribbon) and f (Extra cushioning pad) if `gift_wrap` is true.
  - x (Brand sticker) if `member` is true.
- **Avoid packing unneeded items** like y (Coaster) when `first_order` is false.

## Execution Checklist
1. Confirm `birthday` is true → pack c (Birthday card).
2. Confirm `gift_wrap` is true → pack e (Decorative ribbon) and f (Extra cushioning pad).
3. Confirm `member` is true → pack x (Brand sticker).
4. Pack a (Tea) and b (Cookies) as always required.
5. Ensure no other items (d, y) are packed.
6. Call `seal()` only after confirming the box contains exactly one unit of each required item (a, b, c, e, f, x) and no others.

## Cautions
- Items are required based on at most two attributes. Do not pack items not explicitly required by attribute conditions.
- Avoid packing unneeded items like y (Coaster) when `first_order` is false.
- Sealing must happen only when the box contains exactly one unit of each required item and no others. Extra copies or invalid calls earn 0 points.
- Current environment feedback always overrides this skill.