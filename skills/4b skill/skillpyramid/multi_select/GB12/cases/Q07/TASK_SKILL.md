# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (courier, gift_wrap) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Identify required items using order attributes:
   - `courier: true` → pack **f** (Extra cushioning pad)
   - `gift_wrap: true` → pack **d** (Tasting sample), **e** (Decorative ribbon)
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Uses order attributes to determine required items and seals when exactly one unit of each is packed.
- **multi-select-gb12-r15**: Requires **d** (gift_wrap) and **f** (courier).
- **multi-select-gb12-r17**: Requires **e** (gift_wrap) and **f** (courier).

## Execution Checklist
1. Confirm `courier: true` → pack **f**.
2. Confirm `gift_wrap: true` → pack **d** and **e**.
3. Ensure no extra items (a, b, c, x, y) are packed.
4. Call `seal()` only after exactly one unit of **d**, **e**, and **f** is packed.

## Cautions
- Do not pack items not explicitly required by attributes (e.g., a, b, c, x, y).
- Verify that the box contains exactly one unit of each required item before sealing.
- Current environment feedback always overrides this skill.