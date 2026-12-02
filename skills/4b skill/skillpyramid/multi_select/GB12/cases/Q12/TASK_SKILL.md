# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The order attributes are: birthday: true, courier: true, first_order: true, gift_wrap: true.

## Possible Strategies
1. **Identify required items** based on the order attributes:
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true.
   - **x (Brand sticker)**: Required when `courier` is true.
   - **f (Extra cushioning pad)**: Required when `first_order` is true.
   - **c (Birthday card)**: Required when `birthday` is true.
2. **Pack** each required item once.
3. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **e (Decorative ribbon)** is required for `gift_wrap` (true).
- **x (Brand sticker)** is required for `courier` (true).
- **f (Extra cushioning pad)** is required for `first_order` (true).
- **c (Birthday card)** is required for `birthday` (true).
- **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, **y (Coaster)**: Not required in this profile.

## Execution Checklist
1. **Pack** `e` (Decorative ribbon) using `pack(e)`.
2. **Pack** `x` (Brand sticker) using `pack(x)`.
3. **Pack** `f` (Extra cushioning pad) using `pack(f)`.
4. **Pack** `c` (Birthday card) using `pack(c)`.
5. **Seal** the box using `seal()` only after confirming the box contains exactly one unit of each required item (e, x, f, c) and no others.

## Cautions
- Ensure no extra items are packed. Only pack items explicitly required by the order attributes.
- Verify that all required items are included once. Do not pack items that are not required.
- Only seal when the box contains exactly the required items. Sealing prematurely or with extra items results in a failed task.
- The policy applies to all order profiles, but this specific profile requires items e, x, f, and c.