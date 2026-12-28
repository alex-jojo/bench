# Pack Gift Items Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box based on the order's attributes.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes (birthday, member, first_order, gift_wrap, courier) to determine if it's required.
2. Use the fixed packing policy to decide which items are needed for the gift.
3. Ensure exactly one unit of each required item is packed and no extras.

## Retrieved Lessons
- The policy requires evaluating each item against up to two attributes.
- Gift wrapping (gift_wrap = true) implies items related to wrapping or gift presentation are required.

## Execution Checklist
- Check order attributes: birthday = false, member = false, first_order = false, gift_wrap = true, courier = false.
- Identify required items based on gift_wrap = true: decorative ribbon (e), coaster (y).
- Pack each required item once using `pack(item)`.
- Seal the box once all required items are packed using `seal()`.

## Cautions
- Only pack items explicitly required by the policy.
- Do not add extra items or duplicate units.
- Ensure the final box contains exactly one unit of each required item and no others.
- Current observations and environment feedback always override this skill.