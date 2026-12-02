# Gift Box Packing for Courier with Birthday and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for courier delivery with birthday and gift_wrap attributes, ensuring exactly one unit of required items based on order attributes.

## Possible Strategies
1. Use courier delivery base items (a: Tea, b: Cookies, f: Extra cushioning pad) when courier is true.
2. Add birthday card (c) if birthday is true.
3. Add decorative ribbon (e) if gift_wrap is true.
4. Ensure no extra items (d, x, y) are included unless explicitly required by attributes.
5. Seal the box only when it contains exactly one unit of each required item.

## Retrieved Lessons
- **courier-delivery-gift-packing-pattern**: Handles courier delivery base items (a, b, f) and conditional additions for birthday and gift_wrap.
- **multi-select-gb08-r16**: Integrates birthday (c) and gift_wrap (e) requirements with courier delivery.
- **multi-select-gb08-r10**: Ensures birthday card (c) is included when birthday is true.
- **multi-select-gb08-r13**: Adds decorative ribbon (e) for gift_wrap.

## Execution Checklist
- [Pack `a`](#pack-a) (Tea) - Required for courier delivery.
- [Pack `b`](#pack-b) (Cookies) - Required for courier delivery.
- [Pack `f`](#pack-f) (Extra cushioning pad) - Required for courier delivery.
- [Pack `c`](#pack-c) (Birthday card) - Required for birthday attribute.
- [Pack `e`](#pack-e) (Decorative ribbon) - Required for gift_wrap attribute.
- [Seal](#seal) the box when it contains exactly one unit of `a`, `b`, `c`, `e`, and `f` with no other items.

## Cautions
- Only include items explicitly required by the policy (up to two attributes per item).
- Avoid overpacking by verifying each item is required by at least one attribute.
- Ensure courier delivery specifics match policy (no extra items beyond a, b, f).
- Do not include items like `d` (Tasting sample), `x` (Brand sticker), or `y` (Coaster) unless explicitly required.
- Verify sealing occurs only after confirming the box contains exactly one unit of each required item.

Current observations and environment feedback always override this skill.