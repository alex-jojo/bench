# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
Evaluate each shelf item against order attributes (birthday, member, first_order, gift_wrap, courier) to determine if it is required. Pack exactly one unit of each required item and seal the box when all required items are included.

## Retrieved Lessons
- **Always required items**: `a` (Tea) and `b` (Cookies) are required regardless of order attributes.
- **Conditional requirements**: 
  - `c` (Birthday card) only if `birthday` is true.
  - `f` (Extra cushioning pad) only if `courier` is true or `gift_wrap` is true.
  - `e` (Decorative ribbon) only if `gift_wrap` is true.
  - `x` (Brand sticker) only if `member` is true.
  - `d` (Tasting sample) and `y` (Coaster) only if `first_order` is true.

## Execution Checklist
1. **Check order attributes**: 
   - `birthday`: false → no `c`.
   - `member`: false → no `x`.
   - `first_order`: false → no `d` or `y`.
   - `gift_wrap`: false → no `e` or `f`.
   - `courier`: false → no `f`.
2. **Pack required items**: 
   - `a` (Tea) and `b` (Cookies) are always required.
3. **Seal the box**: 
   - Only after confirming the box contains exactly one unit of each required item (`a` and `b`) and no others.

## Cautions
- The policy is fixed and does not change based on external factors.
- Items are only packed if explicitly required by the attributes.
- The sealed box must contain exactly the items determined by the attribute conditions.
- The order attributes are the sole determinants of packing requirements.

Current observations and environment feedback always override this skill.