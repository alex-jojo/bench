# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a non-birthday order where the customer is a member and gift wrapping is requested. Ensure the box contains exactly one unit of each required item and no others.

## Possible Strategies
1. Use the standard non-birthday gift box schema (items a, b, d) triggered by the `member: true` attribute.
2. Add item e (Decorative ribbon) for gift wrapping (`gift_wrap: true`).
3. Include item x (Brand sticker) based on `member: true` status.
4. Verify against the fixed policy to confirm no unneeded items are included.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: For non-birthday orders, items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are included if `member: true` is present.
- **multi-select-gb11-r19**: Suggests that `gift_wrap: true` may require item `e` (Decorative ribbon), and `member: true` might involve item `x` (Brand sticker), though earlier attempts showed `x` was unneeded in some cases.

## Execution Checklist
1. Confirm `birthday: false` (non-birthday order).
2. Include items `a`, `b`, and `d` based on `member: true`.
3. Add item `e` for `gift_wrap: true`.
4. Include item `x` for `member: true` (despite conflicting evidence in some historical records).
5. Ensure no duplicates or unneeded items (e.g., `c`, `f`, `y`) are packed.
6. Seal the box only when all required items are present exactly once.

## Cautions
- Avoid adding items not explicitly required by the policy (e.g., `f` for courier delivery is irrelevant here).
- Do not assume additional attributes not present in the order (e.g., `courier: false` means no padding required).
- Verify that item `x` is not excluded by other untested conditions (e.g., `gift_wrap: false` in other scenarios).
- Ensure the box contains exactly one unit of each required item and no extras.

Current observations and environment feedback always override this skill.