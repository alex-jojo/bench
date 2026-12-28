# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, birthday, and first_order. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Check if "Birthday card" (c) is required due to birthday = true.
2. Check if "Brand sticker" (x) is required due to member = true.
3. Check if "Extra cushioning pad" (f) is required due to first_order = true.
4. Check if "Tea" (a) and "Cookies" (b) are required due to member = true.

## Retrieved Lessons
- When member is true, pack "Tea" (a) and "Cookies" (b).
- When birthday is true, pack "Birthday card" (c).
- When first_order is true, pack "Extra cushioning pad" (f).
- Items are packed only when their respective conditions are met.
- No item is removed after packing.
- Sealing is only allowed when the box contains exactly one unit of each required item.

## Execution Checklist
- [ ] Pack "Tea" (a) if member is true.
- [ ] Pack "Cookies" (b) if member is true.
- [ ] Pack "Birthday card" (c) if birthday is true.
- [ ] Pack "Extra cushioning pad" (f) if first_order is true.
- [ ] Seal the box after confirming all required items are packed.

## Cautions
- Policy may require items based on combinations of attributes, not individual ones. Verify that no extra items are packed beyond the required set.
- Current observations and environment feedback always override this skill.