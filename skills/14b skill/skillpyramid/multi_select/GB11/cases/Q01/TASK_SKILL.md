# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes like `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.

## Possible Strategies
Evaluate each shelf item against order attributes using evidence from historical records. Pack required items and seal the box when all required items are included with no extraneous items.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides framework for evaluating item inclusion based on order attributes.
- **multi-select-gb11-r17**: Suggests handling of "exactly one unit" requirement and identifies item b (Cookies) as required when `member` is false.
- **multi-select-gb11-r09**: Indicates item x (Brand sticker) is not required when `member` is false.

## Execution Checklist
1. **Evaluate Order Attributes**: Check the values of `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. **Apply Conditional Rules**:
   - Include **b (Cookies)** when `member` is false.
   - Exclude **x (Brand sticker)** when `member` is false.
   - No other items are required when all attributes are false.
3. **Pack Items**: Use `pack(item)` to add required items one unit at a time.
4. **Seal Box**: Call `seal()` only when all required items are included and no unneeded items are present.

## Cautions
- Do not assume item names directly correspond to order attributes; follow strict policy evaluation.
- Ensure no extra copies are packed.
- Verify all required items are included before sealing.

Current observations and environment feedback always override this skill.