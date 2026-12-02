# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (member, birthday, courier) and seal the box when all required items are present.

## Possible Strategies
1. Evaluate order attributes to determine required items.
2. Pack each required item once.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **member, birthday, courier** are true in this profile.
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `member` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **x (Brand sticker)**: Required when `member` and `courier` are true.
- **y (Coaster)**: Required when `courier` is true.

## Execution Checklist
1. **Check attributes**: 
   - `member` = true
   - `birthday` = true
   - `courier` = true
2. **Pack required items**:
   - `a` (Tea)
   - `b` (Cookies)
   - `c` (Birthday card)
   - `d` (Tasting sample)
   - `f` (Extra cushioning pad)
   - `x` (Brand sticker)
   - `y` (Coaster)
3. **Seal the box**:
   - Confirm the box contains exactly one unit of each required item.
   - Ensure no extra items are packed.
   - Reserve one call for sealing.

## Cautions
- Only pack items explicitly required by the attributes.
- Do not pack items not required by the policy.
- Sealing is only allowed when the box meets the exact requirements.
- Items like `e` (Decorative ribbon) are not required in this profile.
- Current observations and environment feedback always override this skill.