# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
Evaluate each shelf item against the five order attributes (birthday, member, first_order, gift_wrap, courier) to determine if it is required. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Determines requirements via attributes.
- **multi-select-gb04-r11**: Member=true, courier=true requires a, b, d (but only applicable if first_order is true).
- **multi-select-gb04-r14**: Courier and member status require specific items when other attributes are false.

## Execution Checklist
1. **Check order attributes**: 
   - If `courier` is true, pack `f` (Extra cushioning pad).
   - If `member` is true, pack `x` (Brand sticker).
   - If `gift_wrap` is true, pack `a`, `b`, `f`, `e`.
   - If `birthday` is true, pack `c` (Birthday card).
   - If `first_order` is true, pack `a`, `b`, `d`, `y`.
2. **Pack exactly one unit of each required item** based on the above rules.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Cautions
- Policy is fixed; do not assume items are required based on names. Verify each item against attributes, not assumptions.
- Courier and member status are critical for determining required items.
- If `gift_wrap` is false, do not pack `a`, `b`, `e`, or `f` unless explicitly required by other attributes.
- In this case, since `gift_wrap` is false, only `f` (courier) and `x` (member) are required.
- Ensure no extra items are added, and the sealed box contains exactly the required items.