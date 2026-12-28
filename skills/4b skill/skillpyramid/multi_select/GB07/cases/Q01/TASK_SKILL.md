# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap, birthday. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
Evaluate each shelf item against the order's attributes to determine if it is required. Items are required based on at most two attributes. If no attributes are true, no items are required.

## Retrieved Lessons
- When no attributes (member, courier, gift_wrap, birthday) are true, no items are required.
- Items are packed only when their respective conditions are met.
- Sealing is only allowed when the box contains exactly one unit of each required item.

## Execution Checklist
- Check order attributes: member, courier, gift_wrap, birthday. All are false in this case.
- Determine no items are required based on the fixed packing policy.
- Call `seal()` immediately as the box is empty and contains exactly one unit of each required item (none).

## Cautions
- Assumes the fixed packing policy applies. If no attributes are true, no items are required.
- Over-packing or under-packing may lead to task failure.
- Current observations and environment feedback always override this skill.