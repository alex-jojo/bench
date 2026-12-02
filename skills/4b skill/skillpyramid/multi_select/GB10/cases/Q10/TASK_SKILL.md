# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, courier) and seal the box. The required items are determined by the current profile: birthday: true, courier: true, member: true.

## Possible Strategies
1. **Evaluate order attributes** to determine required items:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements:
     - c (Birthday card) if birthday is true
     - d (Tasting sample) if courier is true
     - x (Brand sticker) if member is true
2. **Pack exactly one unit of each required item** based on attribute conditions.
3. **Seal the box** only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **Always required items**: a (Tea) and b (Cookies) are required regardless of other attributes.
- **Conditional requirements**:
  - c (Birthday card) is required when `birthday` is true.
  - d (Tasting sample) is required when `courier` is true.
  - x (Brand sticker) is required when `member` is true.
- **Excluded items**: e (Decorative ribbon) and f (Extra cushioning pad) are not required when `gift_wrap` is false (as in this profile). y (Coaster) is not required when `first_order` is false.

## Execution Checklist
1. **Check order attributes**: birthday: true, courier: true, member: true, gift_wrap: false, first_order: false.
2. **Pack required items**:
   - `a` (Tea) - Always required.
   - `b` (Cookies) - Always required.
   - `c` (Birthday card) - Required due to `birthday: true`.
   - `d` (Tasting sample) - Required due to `courier: true`.
   - `x` (Brand sticker) - Required due to `member: true`.
3. **Verify** that the box contains exactly one unit of each required item (a, b, c, d, x) and no other items.
4. **Seal the box** when the box meets the criteria.

## Cautions
- **Avoid packing unneeded items**: e (Decorative ribbon), f (Extra cushioning pad), y (Coaster) are not required in this profile and should not be included.
- **Overlapping attributes**: Ensure no item is packed beyond its required conditions (e.g., `member: true` only triggers x, not other items).
- **Sealing constraints**: Seal only when the box contains exactly one unit of each required item and no extras. Extra packs or invalid calls (e.g., packing unneeded items) will result in a failed task.
- **Attribute dependencies**: If `gift_wrap` were true, e (Decorative ribbon) and f (Extra cushioning pad) would also be required. However, in this profile, they are not needed.