# Gift Box Packing for Courier and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for orders with `courier` and `first_order` attributes set to true, then seal the box.

## Possible Strategies
1. **Check courier status** to include extra cushioning pad (`f`).
2. **Check first_order status** to include tasting sample (`d`).
3. **Avoid other items** unless explicitly required by attributes.
4. **Seal the box** after confirming exactly one unit of each required item.

## Retrieved Lessons
- **pack-f-if-courier**: Mandatory cushioning pad (`f`) for courier delivery.
- **multi-select-gb09-r02**: Tasting sample (`d`) is required for `first_order` = true.
- **multi-select-gb09-r06**: Tasting sample (`d`) is required for `courier` = true.

## Execution Checklist
- **Check `courier` is true**: Call `pack("f")` to add extra cushioning pad.
- **Check `first_order` is true**: Call `pack("d")` to add tasting sample.
- **Verify no other items** are required based on current attributes (no `gift_wrap`, `member`, or `birthday` indicators).
- **Call `seal()`** when the box contains exactly `d` and `f` (no extras, no omissions).

## Cautions
- Assumes no additional attributes (e.g., `gift_wrap`, `member`) require extra items.
- If `gift_wrap` were true, decorative ribbon (`e`) might be required, but it is not in this case.
- Avoid adding items like `x` (Brand sticker) unless explicitly required by other attributes.
- Reserve one call to `seal()` after confirming all required items are included.

Current observations and environment feedback always override this skill.