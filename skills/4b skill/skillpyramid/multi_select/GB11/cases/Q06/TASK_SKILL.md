# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift packing and sealing for orders with `gift_wrap` and `member` true.

## Possible Strategies
1. **Evaluate Attributes**: Check `gift_wrap`, `member`, `first_order`, `birthday`, and `courier` to determine required items.
2. **Pack Required Items**: Based on attribute combinations, pack exactly one unit of each required item.
3. **Seal the Box**: Only after confirming the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Use attributes to determine requirements (e.g., `gift_wrap` → `d`, `e`).
- **multi-select-gb11-r08**: Pack `d` and `e` when `gift_wrap` is true.
- **multi-select-gb11-r16**: `e` is required for `gift_wrap` = true.

## Execution Checklist
- **Check Attributes**: 
  - `gift_wrap` is true → require `d` (Tasting sample) and `e` (Decorative ribbon).
  - `first_order` is false → no additional items from this attribute.
  - `birthday` is false → exclude `c` (Birthday card).
  - `member` is true but no other attributes → no additional items.
- **Pack Items**: Call `pack(d)` and `pack(e)`.
- **Seal Box**: Call `seal()` only after confirming the box contains exactly one unit of `d` and `e`.

## Cautions
- **No Extra Items**: Ensure no unneeded items (e.g., `c`, `f`, `x`, `y`) are packed.
- **Sealing Timing**: Seal only after all required items are packed once.
- **Attribute Exceptions**: Verify that `member` and `gift_wrap` combinations do not require additional items beyond `d` and `e`.
- **Environment Feedback**: Current observations and environment feedback always override this skill.