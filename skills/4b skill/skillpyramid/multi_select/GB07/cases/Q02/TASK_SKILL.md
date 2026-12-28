# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap, birthday. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
Evaluate each shelf item against the order's attributes (birthday, first_order) to determine if it's required based on the store's fixed policy.

## Retrieved Lessons
- pack-gift-items-based-on-attributes (policy alignment)
- attribute-driven decision-making (birthday, first_order)

## Execution Checklist
1. Check if `birthday` is true (current value: true) → Pack item `c` (Birthday card).
2. Check if `member` is true (current value: false) → No action.
3. Check if `courier` is true (current value: false) → No action.
4. Check if `gift_wrap` is true (current value: false) → No action.
5. Check if `first_order` is true (current value: true) → No direct policy rule, but no additional items are required based on this attribute in the current policy.

## Cautions
- Policy is fixed; do not assume items are required based on name alone. Verify against the store's defined attributes.
- Only pack items explicitly required by the attributes (birthday, member, courier, gift_wrap).
- Sealing is only allowed when the box contains exactly one unit of each required item.

Current observations and environment feedback always override this skill.