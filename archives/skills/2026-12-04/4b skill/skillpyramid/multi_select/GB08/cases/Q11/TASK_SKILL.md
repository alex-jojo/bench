# Pack and Seal Gift Box for Courier Delivery with Gift Wrap and Member Status

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs and seals a gift box according to order attributes, using reusable courier delivery logic for essential items when courier delivery is true, gift wrap is true, and member status is true.

## Possible Strategies
1. Identify required items based on order attributes (courier, gift_wrap, member).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **courier-delivery-gift-packing-pattern**: Base items (a: Tea, b: Cookies, f: Extra cushioning pad) are required for courier delivery. Add e (Decorative ribbon) if gift_wrap is true. Add x (Brand sticker) if member is true.
- **multi-select-gb08-r10**: When courier is true, pack a, b, f. If gift_wrap is true, pack e. If member is true, pack x.
- **multi-select-gb08-r13**: When courier is true, pack a, b, f. If gift_wrap is true, pack e. If member is true, pack x.

## Execution Checklist
- **Check order attributes**: courier is true, gift_wrap is true, member is true.
- **Pack required items**:
  - a (Tea) - always required for courier delivery.
  - b (Cookies) - always required for courier delivery.
  - f (Extra cushioning pad) - always required for courier delivery.
  - e (Decorative ribbon) - required for gift_wrap.
  - x (Brand sticker) - required for member status.
- **Verify no extra items**: Ensure no items like d (Tasting sample), c (Birthday card), y (Coaster) are included unless explicitly required.
- **Seal the box**: Only after confirming the box contains exactly one unit of each required item (a, b, f, e, x) and no additional items.

## Cautions
- Ensure no extra items are packed beyond the required ones.
- Verify that all required items are included before sealing.
- Current observations and environment feedback always override this skill.