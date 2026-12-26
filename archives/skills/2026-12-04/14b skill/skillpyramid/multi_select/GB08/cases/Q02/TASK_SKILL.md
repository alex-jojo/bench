# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing for customers with `birthday: true` and `first_order: true`, ensuring compliance with the store's fixed packing policy.

## Possible Strategies
1. Evaluate shelf items against the fixed packing policy using order attributes (`birthday: true`, `first_order: true`).
2. Pack exactly one unit of each required item based on the policy.
3. Seal the box only when all required items are present and no extras are included.

## Retrieved Lessons
- **multi-select-gb08-r07**: Confirmed that `a` (Tea) and `b` (Cookies) are required when `first_order: true`. Other items (e.g., `c`, `d`, `x`, `y`) are not required under this condition.
- **multi-select-gb08-r16**: Confirmed that `c` (Birthday card) is required when `birthday: true`, even if other attributes (e.g., `first_order: true`) are also present.
- **multi-select-gb08-r18**: Confirmed that `a` and `b` are required for `first_order: true`, and `e` is required for `gift_wrap: true` (not applicable here).

## Execution Checklist
1. **Check order attributes**: Confirm `birthday: true` and `first_order: true` from the order slip.
2. **Pack required items**:
   - Pack `a` (Tea) once for `first_order: true`.
   - Pack `b` (Cookies) once for `first_order: true`.
   - Pack `c` (Birthday card) once for `birthday: true`.
3. **Avoid packing other items**: Do not include `d`, `e`, `f`, `x`, or `y` as they are not required under this profile.
4. **Seal the box**: Only after confirming the presence of exactly one unit of `a`, `b`, and `c` with no other items.

## Cautions
- Strictly follow the "one unit per required item" rule; extra units or missing items will fail the task.
- Verify that `birthday: true` and `first_order: true` are explicitly set in the current order before including `c` and `a`/`b`, respectively.
- Do not assume other attributes (e.g., `gift_wrap: true`, `courier: true`) are relevant since they are explicitly false in this profile.
- Avoid including unneeded items like `d`, `e`, `f`, `x`, or `y` as they may cause task failure even if partially rewarded.

Current observations and environment feedback always override this skill.