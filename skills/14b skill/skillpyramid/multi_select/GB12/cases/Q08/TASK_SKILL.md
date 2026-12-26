# Gift Box Packing with Attribute Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (courier=true, first_order=true, gift_wrap=true) and seal it according to strict validation rules.

## Possible Strategies
Evaluate each shelf item against the order's attributes using attribute-based inclusion logic. Pack required items once and seal when all are included.

## Retrieved Lessons
- **multi-select-gb12-r09**: Attribute-based inclusion checks for courier, first_order, and gift_wrap profiles. For example, `f` (Extra cushioning pad) is included if `courier=true`, and `a`/`b` (Tea/Cookies) are included if `first_order=true`.
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation rules include `d` (Tasting sample) when `first_order=true` and `courier=true`, and `e` (Decorative ribbon) when `gift_wrap=true`.

## Execution Checklist
1. Check order attributes: `courier=true`, `first_order=true`, `gift_wrap=true`.
2. Pack items based on attribute rules:
   - `a` (Tea) and `b` (Cookies) for `first_order=true`
   - `d` (Tasting sample) for `first_order=true` and `courier=true`
   - `e` (Decorative ribbon) for `gift_wrap=true`
   - `f` (Extra cushioning pad) for `courier=true`
3. Ensure no unneeded items (e.g., `c`, `x`, `y`) are included.
4. Seal the box only when all required items are present and no extras exist.

## Cautions
- Do not assume item requirements based on item names alone; follow the fixed policy explicitly.
- Verify all inclusions against the order attributes explicitly.
- Sealing must occur only after all required items are included and no extras exist.

Current observations and environment feedback always override this skill.