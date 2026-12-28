# Gift Box Packing for First Order Courier Delivery (No Gift Wrap)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a first-order courier delivery with no gift wrap, ensuring exactly one unit of each required item and proper sealing.

## Possible Strategies
1. Identify required items based on `first_order` and `courier` attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy**: Use attribute-based item selection for first_order and courier delivery.
- **multi-select-gb09-r16**: First_order requires a, b, f, x. Courier delivery requires f. Gift_wrap false requires d.

## Execution Checklist
1. **Pack `a` (Tea)**: Required for `first_order` (true).
2. **Pack `b` (Cookies)**: Required for `first_order` (true).
3. **Pack `d` (Tasting sample)**: Required when `gift_wrap` is false (true).
4. **Pack `f` (Extra cushioning pad)**: Required for `courier` (true).
5. **Pack `x` (Brand sticker)**: Required when `member` is false (true).
6. **Seal** the box after confirming exactly one unit of each required item and no extras.

## Cautions
- Assumes `d` (Tasting sample) is required when `gift_wrap` is false, as per policy.
- Does not include `c` (Birthday card) when `birthday` is false.
- Ensure no extra items are packed; sealing is restricted to the exact packing state.
Current observations and environment feedback always override this skill.