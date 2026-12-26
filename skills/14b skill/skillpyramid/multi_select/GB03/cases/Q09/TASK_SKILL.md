# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by evaluating order attributes (birthday, gift_wrap, courier, member, first_order) against predefined rules, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use conditional-item-inclusion logic to determine items based on order attributes.
2. Pack items a, b, d when member and first_order are true.
3. Include c when birthday is true, e when gift_wrap is true, and f when courier is true.
4. Seal the box only after all required items are included and no unneeded items are present.

## Retrieved Lessons
- **conditional-item-inclusion**: Items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) are included based on birthday, gift_wrap, and courier attributes respectively.
- **multi-select-gb03-r20**: Items a (Tea), b (Cookies), and d (Tasting sample) are required when member and first_order are true.
- **multi-select-gb03-r09**: Excludes y (Coaster) in this profile and confirms inclusion of a, b, d when first_order and gift_wrap are true.

## Execution Checklist
1. Confirm current order attributes: birthday=true, member=true, first_order=true, gift_wrap=true, courier=true.
2. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** due to member and first_order being true.
3. Pack **c (Birthday card)** due to birthday=true.
4. Pack **e (Decorative ribbon)** due to gift_wrap=true.
5. Pack **f (Extra cushioning pad)** due to courier=true.
6. Verify no other items (x, y, etc.) are included.
7. Call `seal()` only after all required items are packed once and no extras are present.

## Cautions
- Do not assume item requirements based on names alone; strictly follow attribute-based rules.
- Verify no extra copies are added (each item must be packed exactly once).
- Exclude y (Coaster) in this profile as including it results in 0 reward.
- Ensure all required items are included based on the current order's attributes.

Current observations and environment feedback always override this skill.