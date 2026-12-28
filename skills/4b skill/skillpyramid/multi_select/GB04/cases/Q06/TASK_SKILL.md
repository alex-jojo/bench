# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
- Evaluate each shelf item against order attributes (gift_wrap, member) to determine inclusion.
- Pack exactly one unit of required items and seal the box.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Abstract skill that determines gift packing requirements based on order attributes.
- **multi-select-gb04-r18**: Gift Box Packing for Birthday, Gift Wrap, and First Order.
- **multi-select-gb04-r20**: Gift Box Packing for Order Attributes.

## Execution Checklist
1. **Check order attributes**: 
   - `gift_wrap` is true → pack `a` (Tea), `b` (Cookies), `e` (Decorative ribbon), `f` (Extra cushioning pad).
   - `member` is true → pack `x` (Brand sticker).
2. **Pack required items**: Call `pack(a)`, `pack(b)`, `pack(e)`, `pack(f)`, `pack(x)`.
3. **Seal the box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Assumes fixed packing policy; does not account for environmental feedback beyond order attributes.
- Conflicts may arise between different retrieved skills (e.g., `multi-select-gb04-r20` vs. `gift-packing-based-on-order-attributes`), but the main skill is prioritized.
- Always verify that the sealed box contains exactly the required items and no extras.