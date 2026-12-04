# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for orders where `birthday: true` and `first_order: true`, ensuring exactly one unit of each required item is included and no extraneous items are added.

## Possible Strategies
1. **Identify required items** based on the combination of `birthday` and `first_order` attributes.
2. **Pack each required item once** using the `pack(item)` command.
3. **Seal the box** only after verifying that all required items are included and no unneeded items are present.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: For non-birthday orders, items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are standard inclusions when `first_order: true`. This suggests that `a`, `b`, and `d` are likely required for `first_order: true` regardless of the `birthday` attribute.
- **multi-select-gb11-r04**: Confirms that `a`, `b`, and `d` are required when `first_order: true`, and `c` (Birthday card) is excluded when `birthday: false`. This implies that `c` should be included when `birthday: true`.
- **multi-select-gb11-r01**: Indicates that `x` (Brand sticker) is unneeded when `member: true` but not explicitly tied to `birthday` or `first_order`. This suggests that `x` is not required in this profile.

## Execution Checklist
1. **Verify order attributes**:
   - Confirm `birthday: true` and `first_order: true`.
2. **Include required items**:
   - Pack `a` (Tea), `b` (Cookies), `c` (Birthday card), and `d` (Tasting sample) exactly once each.
   - Do not include `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) as they are not triggered by the current attributes.
3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of each required item (`a`, `b`, `c`, `d`) and no other items.

## Cautions
- **Avoid including unneeded items**: Items like `e`, `f`, or `x` must not be packed unless explicitly required by the current attributes.
- **Confirm all required items are present**: Missing any of `a`, `b`, `c`, or `d` will result in a failed task.
- **Do not assume additional rules**: The policy explicitly states that each item is evaluated based on up to two attributes. Do not infer requirements beyond the given attributes (`birthday` and `first_order`).

Current observations and environment feedback always override this skill.