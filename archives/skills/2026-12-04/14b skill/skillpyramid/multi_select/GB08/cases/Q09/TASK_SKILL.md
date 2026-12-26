# Gift Box Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
Evaluate each shelf item against the order's attributes using the store's fixed policy. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **multi-select-gb08-r07**: First_order = true triggers required items `a` (Tea) and `b` (Cookies). Other items like `c` (Birthday card) are not required under this condition.
- **multi-select-gb08-r10**: Birthday = true requires `c` (Birthday card). Courier = true requires `f` (Extra cushioning pad). Items `a` and `b` are always required in this profile.
- **multi-select-gb08-r16**: Gift_wrap = true requires `e` (Decorative ribbon). Birthday = true may require `c` (Birthday card) regardless of other attributes.
- **multi-select-gb08-r17**: Gift_wrap = true confirms requirement for `e` (Decorative ribbon). No evidence for other items under these conditions.

## Execution Checklist
1. **Evaluate attributes**: Confirm current order has `birthday: true`, `first_order: true`, `gift_wrap: true`, `courier: true`, and `member: true`.
2. **Pack required items**:
   - `a` (Tea): Required due to `first_order: true` and `member: true`.
   - `b` (Cookies): Required due to `first_order: true` and `member: true`.
   - `c` (Birthday card): Required due to `birthday: true`.
   - `e` (Decorative ribbon): Required due to `gift_wrap: true`.
   - `f` (Extra cushioning pad): Required due to `courier: true`.
3. **Avoid packing extras**: Do not pack `d` (Tasting sample), `x` (Brand sticker), `y` (Coaster), or `e`/`f` unless explicitly required by attributes.
4. **Seal the box**: Confirm exactly one unit of each required item (`a`, `b`, `c`, `e`, `f`) is present. No duplicates or missing items. Use `seal()` as the final action.

## Cautions
- Policy dependencies may require checking attribute combinations, not single attributes.
- Avoid adding items not explicitly required by the policy (e.g., `d`, `x`, `y`).
- Courier delivery (`courier: true`) may require additional protective items like `f`.
- First_order (`first_order: true`) might trigger different items than returning customers.

Current observations and environment feedback always override this skill.