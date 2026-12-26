# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, first_order, etc.) and seal the box with exactly one unit of each required item.

## Possible Strategies
Use order attributes to evaluate each shelf item against inclusion rules derived from historical data. Pack required items once each and seal the box when all requirements are met.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides a generalized framework for evaluating items based on order attributes like `birthday`, `first_order`, and `member`.
- **multi-select-gb11-r17**: Confirms that `a (Tea)`, `b (Cookies)`, and `c (Birthday card)` are required when `birthday: true` and `member: false`.
- **multi-select-gb11-r09**: Reinforces that `c (Birthday card)` is required when `birthday: true` and that `x (Brand sticker)` is excluded when `member: false`.
- **multi-select-gb11-r19**: Highlights that `a (Tea)` and `b (Cookies)` are required when `first_order: true`, but `d (Tasting sample)` and `e (Decorative ribbon)` are not required when `gift_wrap: false`.

## Execution Checklist
1. **Interpret Order Attributes**: Confirm `birthday: true` and `first_order: true` from the order slip.
2. **Evaluate Item Inclusion**:
   - **a (Tea)**: Required when `birthday: true` and `first_order: true`.
   - **b (Cookies)**: Required when `member: false` and `first_order: true`.
   - **c (Birthday card)**: Required when `birthday: true`.
   - **d (Tasting sample)**: Not required when `gift_wrap: false`.
   - **e (Decorative ribbon)**: Not required when `gift_wrap: false`.
   - **f (Extra cushioning pad)**: Not required when `courier: false`.
   - **x (Brand sticker)**: Not required when `member: false`.
   - **y (Coaster)**: No evidence of inclusion in this profile.
3. **Pack Required Items**: Use `pack(item)` to add one unit each of `a`, `b`, and `c`.
4. **Avoid Unneeded Items**: Do not pack `d`, `e`, `f`, `x`, or `y`.
5. **Seal the Box**: Call `seal()` only when the box contains exactly one unit of `a`, `b`, and `c` with no other items.

## Cautions
- Do not assume item requirements based on item names (e.g., `birthday` does not automatically require `c` without explicit rules).
- Avoid including items not explicitly required by the observed conditions (e.g., `d` is excluded when `gift_wrap: false`).
- Seal only when all required items are present and no unneeded items are added.

Current observations and environment feedback always override this skill.