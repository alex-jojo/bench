# Gift-Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the store's fixed packing policy when no order attributes are active (all flags false).

## Possible Strategies
Evaluate each shelf item against the order's attributes (birthday, gift_wrap, courier, member, first_order). Since all attributes are false, no items are conditionally required by the policy. Seal the box empty as no items meet inclusion criteria.

## Retrieved Lessons
- multi-select-gb03-r07: Confirmed that item `c` (Birthday card) is excluded when `birthday` is false.
- multi-select-gb03-r20: Confirmed that items `a`, `b`, and `d` are only included when specific conditions (e.g., `member` and `first_order`) are true, which are false here.
- multi-select-gb03-r15: Confirmed that item `x` (Brand sticker) is explicitly excluded regardless of conditions.

## Execution Checklist
1. Confirm all order attributes (`birthday`, `gift_wrap`, `courier`, `member`, `first_order`) are false.
2. Evaluate each shelf item against the packing policy:
   - No items are required when all attributes are false.
3. Seal the box with no items, as no required items are present.

## Cautions
- Do not assume items are required based on their names (e.g., "Birthday card" is not required when `birthday` is false).
- Ensure no extra copies are added, even if items are present on the shelf.
- Respect the fixed packing policy even if it results in an empty box when no conditions are met.

Current observations and environment feedback always override this skill.