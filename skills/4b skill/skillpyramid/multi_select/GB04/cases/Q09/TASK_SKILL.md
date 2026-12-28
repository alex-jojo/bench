# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
Evaluate each shelf item against the order's attributes to determine if it is required. Items are required based on up to two of the five attributes. Pack exactly one unit of each required item and seal the box when all required items are present.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Defines the core logic of attribute-driven packing.
- **multi-select-gb04-r18**: Specifies that `first_order` requires `a`, `b`, and `d`.
- **multi-select-gb04-r11**: Indicates that `member` requires `x` (Brand sticker).
- **multi-select-gb04-r15**: Clarifies that `gift_wrap` requires `a`, `b`, and `e`.
- **multi-select-gb04-r20**: Confirms that `gift_wrap` requires `a`, `b`, and `f`.

## Execution Checklist
1. **Check if birthday is true**: If yes, pack `c` (Birthday card).
2. **Check if courier is true**: If yes, pack `f` (Extra cushioning pad).
3. **Check if first_order is true**: If yes, pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
4. **Check if gift_wrap is true**: If yes, pack `a` (Tea), `b` (Cookies), `e` (Decorative ribbon), and `f` (Extra cushioning pad).
5. **Check if member is true**: If yes, pack `x` (Brand sticker).
6. **Pack all required items**: Ensure each required item is packed exactly once.
7. **Seal the box**: Call `seal()` only when the box contains exactly one unit of each required item and no others.

## Cautions
- Do not assume items are required based on attribute names. Verify each item against the fixed packing policy.
- Items may be required by multiple attributes (e.g., `a` and `b` are required by both `first_order` and `gift_wrap`), but they should only be packed once.
- The sealed box must contain exactly the items determined by the attribute conditions, with no extra or missing items.
- Current environment feedback always overrides this skill.