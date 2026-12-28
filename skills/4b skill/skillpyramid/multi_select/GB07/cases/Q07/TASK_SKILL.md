# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: courier, gift_wrap. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Identify required items based on courier and gift_wrap attributes.
2. Pack one unit of each required item.
3. Seal the box when complete.

## Retrieved Lessons
- Courier delivery requires items d (Tasting sample) and f (Extra cushioning pad).
- Gift wrapping requires items e (Decorative ribbon) and y (Coaster).
- No items are required for birthday, member, or first_order in this scenario.

## Execution Checklist
- Check that courier is true (current value: true) → pack d, f.
- Check that gift_wrap is true (current value: true) → pack e, y.
- Ensure no other items are added (a, b, c, x are not required here).
- Confirm box contains exactly d, f, e, y → seal().

## Cautions
- Only pack items explicitly required by attributes (courier and gift_wrap).
- Do not include items like a (Tea), b (Cookies), c (Birthday card), or x (Brand sticker) if their attributes are false.
- Sealing is only allowed when the box contains exactly the required items, no extras, and no unneeded items.
- Current observations and environment feedback always override this skill.