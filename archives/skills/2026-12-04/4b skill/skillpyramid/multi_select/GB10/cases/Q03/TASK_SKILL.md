# Gift Packing for Birthday, First Order, and Member Status

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a customer with birthday: true, first_order: true, member: true, and seal it when complete.

## Possible Strategies
1. Identify required items based on order attributes (birthday, first_order, member).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required**: `a` (Tea), `b` (Cookies)
- **Conditional requirements**:
  - `c` (Birthday card) if `birthday` is true
  - `x` (Brand sticker) if `member` is true
  - `y` (Coaster) if `first_order` is true
- **Excluded items**: `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad) due to `gift_wrap` and `courier` being false.

## Execution Checklist
1. **Pack `a` (Tea)**: Always required.
2. **Pack `b` (Cookies)**: Always required.
3. **Pack `c` (Birthday card)**: Required because `birthday` is true.
4. **Pack `x` (Brand sticker)**: Required because `member` is true.
5. **Pack `y` (Coaster)**: Required because `first_order` is true.
6. **Seal the box**: Only after confirming the box contains exactly one unit of each required item (`a`, `b`, `c`, `x`, `y`) and no others.

## Cautions
- Ensure no extra items are packed (e.g., `d`, `e`, `f`).
- Verify that all required items are present based on the current order attributes.
- Only seal when the box contains exactly one unit of each required item and no others.
- If `gift_wrap` or `courier` attributes change, re-evaluate required items.