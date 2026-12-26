# Gift Box Packing for Courier Delivery with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for non-birthday orders with courier delivery and gift wrap, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use standard non-birthday item inclusion rules (a, b, d) when courier or member/first_order attributes are true.
2. Add courier-specific padding (f) and gift wrap-specific ribbon (e) based on observed patterns.
3. Avoid unneeded items like c (Birthday card), x (Brand sticker), and y (Coaster) for non-birthday orders.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: Confirms items a (Tea), b (Cookies), and d (Tasting sample) are standard non-birthday inclusions when courier, first_order, or member attributes are true.
- **multi-select-gb11-r01**: Demonstrates that courier delivery requires f (Extra cushioning pad) and excludes x (Brand sticker) even with membership.
- **multi-select-gb11-r19**: Shows gift wrap (gift_wrap: true) likely requires e (Decorative ribbon), despite initial uncertainty.

## Execution Checklist
1. Verify order attributes: birthday=false, courier=true, gift_wrap=true.
2. Pack items based on confirmed rules:
   - Include a (Tea), b (Cookies), d (Tasting sample) for non-birthday orders with courier=true.
   - Add f (Extra cushioning pad) for courier delivery.
   - Include e (Decorative ribbon) for gift_wrap=true.
3. Avoid unneeded items: c, x, y are excluded for non-birthday orders.
4. Ensure exactly one unit of each required item is packed.
5. Seal the box only when all required items are present with no extras.

## Cautions
- Do not assume item requirements beyond confirmed attributes (e.g., no evidence that e is required without gift_wrap).
- Verify that courier-specific items (f) and gift_wrap-specific items (e) are included in this profile.
- Avoid adding items not explicitly required by the policy (e.g., x, y, c for non-birthday orders).

Current observations and environment feedback always override this skill.