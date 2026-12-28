# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (birthday, first_order) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Identify required items using order attributes:
   - **Birthday** (true): Include "Birthday card" (c).
   - **First order** (true): Include "Tea" (a) and "Cookies" (b).
2. Pack one unit of each required item.
3. Seal the box only when all required items are packed once and no extras are included.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Uses attributes to determine required items and seals when exactly one unit of each is packed.
- **multi-select-gb12-r15**: Confirms "Birthday card" (c) is required when birthday is true.
- **multi-select-gb12-r02**: Confirms "Tea" (a) and "Cookies" (b) are required when first_order is true.
- **multi-select-gb12-r17**: Validates that "Birthday card" (c) is always required when birthday is true.

## Execution Checklist
1. Check order attributes: birthday = true, first_order = true.
2. Pack "Tea" (a), "Cookies" (b), and "Birthday card" (c).
3. Confirm box contains exactly one unit of each required item (a, b, c).
4. Seal the box only when the box meets the exact item count criteria.

## Cautions
- Ensure no extra items (e.g., d, e, f, x, y) are packed beyond required items.
- Verify that all required items (a, b, c) are included before sealing.
- Do not seal the box until the box contains exactly one unit of each required item and no others.
- Current environment feedback always overrides this skill.