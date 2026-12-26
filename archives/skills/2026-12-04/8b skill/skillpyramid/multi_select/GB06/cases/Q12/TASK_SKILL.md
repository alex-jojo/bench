# Gift Box Packing for Birthday, Courier, and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on the order attributes (birthday, courier, first_order) and pack them exactly once, then seal the box.

## Possible Strategies
1. **Identify required items** based on the order attributes:
   - **Birthday card (c)**: Required when `birthday` is true.
   - **Cookies (b)**: Required when `first_order` is true.
   - **Extra cushioning pad (f)**: Required when `first_order` is true.
   - **Decorative ribbon (e)**: Required only if `gift_wrap` is true (not applicable here).
   - **Other items**: Not required based on current attributes.

2. **Pack exactly one unit** of each required item using the `pack(item)` tool.

3. **Seal the box** using the `seal()` tool after confirming all required items are included.

## Retrieved Lessons
- **Item c (Birthday card)**: Required when `birthday` is true (confirmed by historical records).
- **Items b (Cookies) and f (Extra cushioning pad)**: Required when `first_order` is true (confirmed by historical records).
- **Item e (Decorative ribbon)**: Not required here as `gift_wrap` is false.
- **Items a (Tea), x (Brand sticker), y (Coaster)**: Not required based on current attributes.

## Execution Checklist
- **Check order attributes**: Confirm `birthday` is true, `first_order` is true, and `courier` is true.
- **Pack required items**:
  - Call `pack("c")` for the Birthday card.
  - Call `pack("b")` for Cookies.
  - Call `pack("f")` for Extra cushioning pad.
- **Verify box contents**: Ensure the box contains exactly the required items (no extras).
- **Seal the box**: Call `seal()` after confirming the box is correctly packed.

## Cautions
- **Avoid packing unneeded items**: Do not include items like `a`, `x`, or `y` unless their inclusion rules are explicitly triggered by attributes.
- **No item removal**: Once packed, items cannot be removed. Ensure all required items are included before sealing.
- **Seal only when ready**: Sealing the box without all required items will result in task failure.
- **Attribute dependencies**: The current profile (birthday: true, first_order: true, courier: true) dictates the inclusion of `c`, `b`, and `f`.

Current observations and environment feedback always override this skill.