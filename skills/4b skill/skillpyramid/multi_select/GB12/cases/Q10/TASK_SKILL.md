# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (birthday, courier, member) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Identify required items using order attributes:
   - `birthday` true → pack `c` (Birthday card)
   - `courier` true → pack `f` (Extra cushioning pad)
   - `member` true → no direct item requirement in current profile
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **c (Birthday card)** is required when `birthday` is true (confirmed by multiple skills).
- **f (Extra cushioning pad)** is required when `courier` is true (confirmed by multiple skills).
- **a (Tea)** and **b (Cookies)** are not tied to any attributes in this profile.
- **d (Tasting sample)**, **e (Decorative ribbon)**, **x (Brand sticker)**, and **y (Coaster)** are not required based on current attributes.

## Execution Checklist
- [Pack `c` (Birthday card)](pack("c"))
- [Pack `f` (Extra cushioning pad)](pack("f"))
- [Seal the box](seal())

## Cautions
- Only pack items explicitly required by the attributes (birthday, courier).
- Ensure no extra items are packed beyond required ones.
- Sealing is only allowed when the box contains exactly one unit of each required item and no others.
- Current environment feedback always overrides this skill.

Current observations and environment feedback always override this skill.