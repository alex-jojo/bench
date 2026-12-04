# Gift Box Policy for Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with `birthday`: true, `member`: true, and `first_order`: true, using predefined rules to determine required items and ensuring exactly one unit of each is packed.

## Possible Strategies
1. Evaluate shelf items against order attributes using predefined rules
2. Pack items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), and x (Brand sticker) based on profile conditions
3. Use conditional logic for standard gift items (c, e, f) through shared rules

## Retrieved Lessons
- **multi-select-gb05-r15**: Birthday cards (item c) are required when `birthday`: true
- **multi-select-gb05-r05**: First orders require additional items (item d) beyond standard packaging
- **multi-select-gb05-r12**: Member profiles with `birthday`: true trigger special inclusions (items a, b)

## Execution Checklist
1. Confirm `birthday`: true, `member`: true, and `first_order`: true from order attributes
2. Pack **a (Tea)** and **b (Cookies)** as required for member profiles with birthday=true
3. Pack **c (Birthday card)** as required for birthday=true
4. Pack **d (Tasting sample)** as required for first_order=true
5. Pack **x (Brand sticker)** as required for member=true
6. Exclude **e (Decorative ribbon)**, **f (Extra cushioning pad)**, and **y (Coaster)** since `gift_wrap`: false and `courier`: false
7. Verify no items are packed beyond a, b, c, d, x
8. Seal the box only when all required items are present and no extras

## Cautions
- Must strictly follow packing policy rules to avoid incorrect item inclusion
- Cannot assume item requirements beyond the defined attributes
- Must verify no duplicate items are packed accidentally
- Ensure `gift_wrap` and `courier` status is checked to exclude ribbon/coaster

Current observations and environment feedback always override this skill.