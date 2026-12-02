# Gift Box Packing Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The current profile has `birthday: true`, `gift_wrap: true`, and `member: true`.

## Possible Strategies
1. **Identify required items** based on the order's attributes: `birthday`, `member`, and `gift_wrap`.
2. **Pack one unit** of each required item.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r13**: Required items include `c (Birthday card)` when `birthday` is true, `b (Cookies)` when `member` is true and `gift_wrap` is true, and `e (Decorative ribbon)` when `gift_wrap` is true.
- **multi-select-gb03-r09**: `b (Cookies)` is required when `gift_wrap` is true, and `c (Birthday card)` is required when `birthday` is true.
- **multi-select-gb03-r16**: `e (Decorative ribbon)` is required when `gift_wrap` is true.

## Execution Checklist
1. **Check attributes**: `birthday: true`, `member: true`, `gift_wrap: true`.
2. **Pack items**:
   - `b (Cookies)` is required due to `gift_wrap` and `member`.
   - `c (Birthday card)` is required due to `birthday`.
   - `e (Decorative ribbon)` is required due to `gift_wrap`.
3. **Seal the box** after confirming exactly one unit of each required item (`b`, `c`, `e`) and no others.

## Cautions
- Avoid adding unneeded items like `a (Tea)`, `d (Tasting sample)`, `f (Extra cushioning pad)`, `x (Brand sticker)`, or `y (Coaster)` unless explicitly required by other attributes.
- Ensure the box contains exactly one unit of each required item and no extra items. Failure to do so results in `task_success: false`.
- The current profile does not include `first_order: true` or `courier: true`, so items related to these attributes (e.g., `a`, `d`, `f`) are not required.