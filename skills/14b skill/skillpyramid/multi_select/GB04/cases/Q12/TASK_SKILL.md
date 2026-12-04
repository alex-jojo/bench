# Gift Box Packing for First Order with Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the fixed packing policy for orders with `first_order: true` and `courier: true`, ensuring exactly one unit of each required item is included and no extraneous items.

## Possible Strategies
Evaluate each shelf item against the current order attributes (`first_order: true`, `courier: true`, `birthday: false`, `member: false`, `gift_wrap: false`) to determine inclusion. Pack required items based on patterns from retrieved skills and seal the box when all required items are present.

## Retrieved Lessons
- **multi-select-gb04-r08**: Confirms that `gift_wrap: true` would include `e` (Decorative ribbon), but this is not needed here.
- **multi-select-gb04-r11**: Shows that `first_order: true` and `courier: true` typically include `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
- **multi-select-gb04-r15**: Indicates `courier: true` requires `f` (Extra cushioning pad) and `first_order: true` requires `a` (Tea) and `d` (Tasting sample).

## Execution Checklist
1. **Evaluate item inclusion**:
   - **a (Tea)**: Required due to `first_order: true`.
   - **b (Cookies)**: Required due to `first_order: true` (observed in r11).
   - **d (Tasting sample)**: Required due to `first_order: true` and `courier: true`.
   - **f (Extra cushioning pad)**: Required due to `courier: true`.
   - **c (Birthday card)**: Excluded because `birthday: false`.
   - **e, x, y**: Excluded as no attributes trigger their inclusion.

2. **Pack each required item once**:
   - Use `pack("a")`, `pack("b")`, `pack("d")`, and `pack("f")` to add one unit of each item.

3. **Seal the box**:
   - Call `seal()` only after all required items are packed and no extra items are present.

## Cautions
- No explicit rules govern the combination of `first_order: true` and `courier: true` for all items. Rely on attribute-based evaluation.
- Avoid including items like `e`, `x`, or `y` unless explicitly triggered by order attributes.
- Ensure the box contains **exactly one unit** of each required item and **no duplicates**.

Current observations and environment feedback always override this skill.