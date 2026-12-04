# Gift Box Conditional Pack Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for customers with `birthday: true`, `member: true`, and `courier: true` profiles by applying conditional logic to include required items and exclude others.

## Possible Strategies
Evaluate shelf items against current profile attributes using fixed policy rules that associate items with specific attribute combinations. Prioritize items required by birthday and membership status, while excluding items not supported by current conditions.

## Retrieved Lessons
- **multi-select-gb05-r15**: Birthday and membership attributes determine inclusion of standard gift items (c, e, f) through conditional logic.
- **multi-select-gb05-r05**: Ensures exactly one unit of each required item is packed, with strict verification against attribute conditions.
- **multi-select-gb05-r01**: Profiles with `member: true` require Brand sticker (x), while birthday (true) requires Birthday card (c).

## Execution Checklist
1. Check current order attributes: birthday=true, member=true, courier=true, first_order=false, gift_wrap=false
2. Pack **c (Birthday card)** required by birthday=true
3. Pack **x (Brand sticker)** required by member=true
4. Exclude **a, b, d, e, f, y** as they depend on first_order=true, gift_wrap=true, or courier-specific rules not triggered
5. Confirm box contains only [c, x] with no duplicates
6. Seal the box when all required items are included exactly once

## Cautions
- Avoid adding items not explicitly required by current attributes (e.g., no extra cushioning pads or ribbons)
- Do not exceed one unit of any required item
- Reserve final call for sealing after verification
- Courier=true has no direct impact on item inclusion in this profile

Current observations and environment feedback always override this skill.