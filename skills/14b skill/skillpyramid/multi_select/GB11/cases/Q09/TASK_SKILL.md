# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
Determine required items by evaluating order attributes against predefined inclusion rules from historical data. Pack each required item once and seal the box.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides attribute-based inclusion logic for items like `c` (birthday card) for `birthday: true` and `e` (decorative ribbon) for `gift_wrap: true`.
- **multi-select-gb11-r09**: Confirms `c` is required when `birthday: true` and `e` is required when `gift_wrap: true`.
- **multi-select-gb11-r17**: Suggests `a` (tea), `b` (cookies), and `c` (birthday card) are required when `birthday: true` and `first_order: true`.
- **multi-select-gb11-r19**: Indicates `b` (cookies) and `e` (decorative ribbon) are required when `gift_wrap: true`, and `a` (tea) and `d` (tasting sample) are required when `first_order: true`.
- **multi-select-gb11-r07**: Suggests `f` (extra cushioning pad) is required when `courier: true`.

## Execution Checklist
1. **Evaluate Order Attributes**: Confirm `birthday: true`, `gift_wrap: true`, `first_order: true`, `courier: true`, and `member: true`.
2. **Pack Required Items**:
   - `a` (Tea): Required by `birthday: true` and `first_order: true`.
   - `b` (Cookies): Required by `gift_wrap: true` and `first_order: true`.
   - `c` (Birthday card): Required by `birthday: true`.
   - `d` (Tasting sample): Required by `first_order: true`.
   - `e` (Decorative ribbon): Required by `gift_wrap: true`.
   - `f` (Extra cushioning pad): Required by `courier: true` (provisional rule from r07).
3. **Avoid Unneeded Items**: Do not pack `x` (Brand sticker) or `y` (Coaster) as no rules confirm their inclusion under current attributes.
4. **Seal Box**: Ensure exactly one unit of each required item is present and no unneeded items.

## Cautions
- **Provisional Rules**: Some item inclusions (e.g., `f` for `courier: true`) are based on limited historical data and may require validation.
- **Attribute Conflicts**: Avoid assuming item requirements based on item names alone (e.g., `birthday` does not automatically require `c` without explicit rules).
- **Unconfirmed Items**: `x` and `y` are excluded due to lack of evidence for their inclusion under current attributes.

Current observations and environment feedback always override this skill.