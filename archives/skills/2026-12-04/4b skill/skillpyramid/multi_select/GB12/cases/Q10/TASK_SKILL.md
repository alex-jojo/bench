# Gift Box Packing Policy for Birthday, Member, and Courier Profiles

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `birthday: true`, `member: true`, and `courier: true`, and seal the box with no extra items.

## Possible Strategies
1. **Identify required items** based on the order attributes:
   - **c (Birthday card)**: Required when `birthday` is true.
   - **e (Decorative ribbon)**: Required when `courier` is true.
   - **x (Brand sticker)**: Required when `courier` is true.
   - **f (Extra cushioning pad)**: Required when `first_order` is true (not applicable here).
   - **a (Tea)** and **b (Cookies)**: Required when `member` is true and `first_order` is true (not applicable here).
   - **d (Tasting sample)**: Required when `courier` is true (not applicable here).
   - **y (Coaster)**: Never required.

2. **Pack** items based on the above rules, ensuring no extra items are included.

3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Birthday card (c)** is always required when `birthday` is true.
- **Decorative ribbon (e)** and **brand sticker (x)** are required when `courier` is true.
- **Extra cushioning pad (f)** is not required here because `first_order` is false.
- **Tea (a)** and **cookies (b)** are not required here because `first_order` is false.
- **Tasting sample (d)** and **coaster (y)** are never required in this profile.

## Execution Checklist
- **Check attributes**: Confirm `birthday: true`, `member: true`, `courier: true`, and `first_order: false`.
- **Pack items**:
  - `c` (Birthday card) for `birthday: true`.
  - `e` (Decorative ribbon) for `courier: true`.
  - `x` (Brand sticker) for `courier: true`.
- **Seal** the box only after confirming it contains exactly one unit of each required item (c, e, x) and no others.

## Cautions
- Ensure no extra items are packed (e.g., avoid adding `a`, `b`, `d`, `f`, `y`).
- Follow the fixed policy strictly: items are required based on explicit attribute conditions.
- Do not remove items after packing.
- Current observations and environment feedback always override this skill.