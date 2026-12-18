# Gift Box Packing Policy for First Order with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for a gift box based on order attributes (first_order=true, gift_wrap=true, courier=true) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. **Identify required items** using the following rules derived from historical patterns:
   - **a (Tea)**: Always required (confirmed in multiple trajectories).
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true (explicitly stated in skill r10).
   - **f (Extra cushioning pad)**: Required when `courier` is true (confirmed in skill r14).
   - **y (Coaster)**: Required when `courier` is true (explicitly stated in skill r10).

2. **Avoid packing** items not explicitly required, such as:
   - **b (Cookies)**: Only required when `gift_wrap` is false (not applicable here).
   - **d (Tasting sample)**: Never required (confirmed in skill r10).
   - **x (Brand sticker)**: Only required if `member` is true (not applicable here).
   - **c (Birthday card)**: Only required if `birthday` is true (not applicable here).

3. **Seal the box** only after confirming exactly one unit of each required item (no extras).

## Retrieved Lessons
- **Skill r10**: Confirms `a` is always required, `e` is required for `gift_wrap=true`, and `y` is required for `courier=true`.
- **Skill r14**: Confirms `f` is required for `courier=true`.
- **Skill r03**: Highlights that `b` is only required when `gift_wrap=false`, which does not apply here.
- **Skill r19**: Indicates `d` is never required, reinforcing its exclusion.

## Execution Checklist
- **Check order attributes**: Confirm `first_order=true`, `gift_wrap=true`, `courier=true`.
- **Pack items**:
  - `a` (Tea) - Always required.
  - `e` (Decorative ribbon) - Required for `gift_wrap=true`.
  - `f` (Extra cushioning pad) - Required for `courier=true`.
  - `y` (Coaster) - Required for `courier=true`.
- **Verify** the box contains exactly these four items (no extras).
- **Seal** the box when the above conditions are met.

## Cautions
- **Do not include** items like `b`, `d`, `x`, or `c` unless explicitly required by other attributes (e.g., `birthday=true`).
- **Avoid overpacking** by strictly following the required item list derived from the current profile.
- **Double-check** the box contents before sealing to ensure no unneeded items are included.

Current observations and environment feedback always override this skill.