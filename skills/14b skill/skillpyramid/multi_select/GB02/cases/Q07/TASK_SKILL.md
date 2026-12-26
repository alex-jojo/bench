# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box containing exactly one unit of each required item based on the current order's attributes (courier, gift_wrap, etc.), then seal it.

## Possible Strategies
Evaluate each shelf item against the current order's attributes (courier, gift_wrap) to determine inclusion. Pack one unit of each required item, then seal when all required items are included.

## Retrieved Lessons
- **multi-select-gb02-r10**: Confirmed that `f` (Extra cushioning pad) is required when `courier` is true. Also emphasized the "exactly one unit" requirement.
- **multi-select-gb02-r06**: Highlighted that `f` is required for courier delivery and that unneeded items like `x` (Brand sticker) must be excluded.
- **multi-select-gb02-r17**: Suggested that `e` (Decorative ribbon) and `f` (cushioning pad) are included when `gift_wrap` is true.

## Execution Checklist
1. **Check order attributes**: Confirm `courier` is true and `gift_wrap` is true.
2. **Evaluate item inclusion**:
   - **f (Extra cushioning pad)**: Required due to `courier` being true.
   - **e (Decorative ribbon)**: Required due to `gift_wrap` being true.
   - **Other items (a, b, c, d, x, y)**: No evidence of requirement under current attributes (`first_order` is false, `birthday` is false).
3. **Pack required items**: Use `pack("e")` and `pack("f")` to add one unit each.
4. **Seal the box**: Use `seal()` only when the box contains exactly `e` and `f` and no other items.

## Cautions
- Do not assume items are required based on names (e.g., `c` [Birthday card] when `birthday` is false).
- Ensure no extraneous items are packed (e.g., `y` [Coaster] is explicitly excluded).
- The fixed packing policy may not align with intuitive expectations; strictly follow attribute-based rules.

Current observations and environment feedback always override this skill.