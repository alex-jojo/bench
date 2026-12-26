# Gift Box Packing for First-Order Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a first-order gift box based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. **Identify Required Items**: 
   - **Item b (Cookies)**: Required for all first-order profiles (confirmed by R08 and R13).
   - **Item f (Extra cushioning pad)**: Required for first-order profiles (confirmed by R08).
   - **Item d (Tasting sample)**: Required only if `gift_wrap` is true (delegated to gift-wrap-decorative-ribbon skill).
   - **Item e (Decorative ribbon)**: Required if `gift_wrap` is true (delegated to gift-wrap-decorative-ribbon skill).
   - **Item x (Brand sticker)**: Required if `member` is true (not applicable here).
   - **Item y (Coaster)**: Not required for this profile (no attributes trigger it).

2. **Packing Procedure**:
   - Pack **b** and **f** as required for first-order profiles.
   - If `gift_wrap` is true, invoke gift-wrap-decorative-ribbon to include **d** and **e**.
   - Avoid packing other items (a, c, x, y) as they are not required for this profile.

3. **Sealing**:
   - Seal the box only after confirming exactly **b** and **f** (and **d/e** if applicable) are included with no extras.

## Retrieved Lessons
- **multi-select-gb06-r08**: Confirmed **b** and **f** are required for first_order = true.
- **multi-select-gb06-r13**: Reinforced **b** and **d** are required for first_order = true, but **d** depends on `gift_wrap`.
- **multi-select-gb06-r15**: Clarified **x** is required for `member` = true, which is not applicable here.
- **multi-select-gb06-r14**: Highlighted **a**, **b**, **d** are required for first_order = true and `member` = true, but `member` is false here.

## Execution Checklist
- **Check first_order = true**: Confirm the profile is a first-order customer.
- **Pack item b (Cookies)**: First-order customers always require cookies.
- **Pack item f (Extra cushioning pad)**: First-order customers always require cushioning.
- **Check gift_wrap = true**: If true, invoke gift-wrap-decorative-ribbon to include **d** and **e**.
- **Avoid packing other items**: Do not include **a**, **c**, **x**, or **y** as they are not required for this profile.
- **Seal the box**: Only after confirming exactly **b** and **f** (and **d/e** if applicable) are included with no extras.

## Cautions
- **Do not include extra items**: Packing unneeded items (e.g., **a**, **c**, **x**, **y**) will result in task failure.
- **Avoid over-packing**: Only one unit of each required item should be packed.
- **Depends on gift-wrap-decorative-ribbon**: If `gift_wrap` is true, ensure **d** and **e** are included via the delegated skill.
- **Profile-specific rules**: This skill only applies to first-order customers; other profiles may require different items.

Current observations and environment feedback always override this skill.