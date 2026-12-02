# Gift Box Packing for Profile-Based Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven item selection for a gift box based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
1. Evaluate each shelf item against the current order attributes.
2. Apply the fixed packing policy to determine required items.
3. Pack exactly one unit of each required item.
4. Seal the box when complete.

## Retrieved Lessons
- **multi-select-gb11-r08**: Attribute-based selection for first_order and gift_wrap.
- **multi-select-gb11-r16**: Policy application for first_order and gift_wrap.
- **multi-select-gb11-r04**: Item prioritization based on first_order.

## Execution Checklist
1. **Check attributes**: birthday = true, member = true, first_order = false, gift_wrap = false, courier = false.
2. **Evaluate items**:
   - **a (Tea)**: Not required (first_order is false).
   - **b (Cookies)**: Not required (first_order is false).
   - **c (Birthday card)**: Uncertain (birthday is true but no explicit rule in policies).
   - **d (Tasting sample)**: Not required (first_order is false and gift_wrap is false).
   - **e (Decorative ribbon)**: Not required (gift_wrap is false).
   - **f (Extra cushioning pad)**: Not required (courier is false).
   - **x (Brand sticker)**: Not required (gift_wrap is false and member is true but no rule applies).
   - **y (Coaster)**: Not required (gift_wrap is false).
3. **Pack required items**: None based on clear policy rules.
4. **Seal the box**: Only when empty (no required items).

## Cautions
- Avoid overpacking or underpacking.
- Ensure no item is added beyond the fixed policy's requirements.
- If uncertain about an item's requirement, follow the most specific policy rule.
- Current observations and environment feedback always override this skill.