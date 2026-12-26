# Attribute-Based Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer order attributes (birthday, first_order, member, gift_wrap, courier) and seal the box when all required items are included.

## Possible Strategies
1. Evaluate order attributes to determine required items.
2. Pack one unit of each required item.
3. Seal the box only when all required items are included and no extras are present.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Use attribute-specific rules to determine item inclusion (e.g., first_order → a, b; birthday → c; courier → d, f; gift_wrap → e, y; member → x).
- **attribute-driven-gift-packing**: Map attributes to items (e.g., first_order requires a, b; birthday requires c; courier requires d, f; gift_wrap requires e, y; member requires x).

## Execution Checklist
1. **Check order attributes**:
   - `birthday` is true → pack `c` (Birthday card).
   - `first_order` is true → pack `a` (Tea), `b` (Cookies).
   - `courier` is false → do not pack `d` (Tasting sample), `f` (Extra cushioning pad).
   - `gift_wrap` is false → do not pack `e` (Decorative ribbon), `y` (Coaster).
   - `member` is false → do not pack `x` (Brand sticker).

2. **Pack required items**:
   - Call `pack("a")` (Tea).
   - Call `pack("b")` (Cookies).
   - Call `pack("c")` (Birthday card).

3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of `a`, `b`, and `c` and no other items.

## Cautions
- **Overpacking**: Avoid adding items not required by attributes (e.g., `d`, `e`, `f`, `x`, `y`).
- **Underpacking**: Ensure all required items (a, b, c) are included.
- **Sealing**: Only seal when the box meets the exact criteria (one unit of each required item, no extras).
- **Attribute Conflicts**: If multiple attributes apply, prioritize the most specific rule (e.g., birthday overrides first_order for c).