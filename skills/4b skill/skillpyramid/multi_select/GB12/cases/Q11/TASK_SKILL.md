# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes to determine if it is required.
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Determines required items via attributes.
- **multi-select-gb12-r15**: Handles multi-select logic for courier and gift_wrap.
- **multi-select-gb12-r17**: Handles multi-select logic for gift_wrap and courier.
- **multi-select-gb12-r02**: Handles multi-select logic for first_order and courier.

## Execution Checklist
1. **Check order attributes**: 
   - `birthday`: false → Birthday card (c) is not required.
   - `member`: true → No direct item requirement in current profile.
   - `first_order`: false → No direct item requirement in current profile.
   - `gift_wrap`: true → Tasting sample (d) and Decorative ribbon (e) are required.
   - `courier`: true → Extra cushioning pad (f) is required.

2. **Pack required items**:
   - `d` (Tasting sample): Required for gift_wrap.
   - `e` (Decorative ribbon): Required for gift_wrap.
   - `f` (Extra cushioning pad): Required for courier.

3. **Seal the box**:
   - Confirm box contains exactly one unit of each required item (d, e, f).
   - Ensure no extra items are packed beyond required ones.

## Cautions
- **Items not linked to attributes**: a (Tea), b (Cookies), x (Brand sticker), y (Coaster) are not required in this profile.
- **Policy constraints**: Items are required based on at most two attributes. Member status (true) does not directly influence item selection in this profile.
- **Environment feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.