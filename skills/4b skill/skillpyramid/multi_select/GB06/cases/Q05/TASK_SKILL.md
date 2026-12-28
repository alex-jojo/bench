# Gift Wrap-Specific Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order when "gift_wrap" is true, and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Identify required items based on the "gift_wrap" attribute being true
2. Pack exactly one unit of each required item
3. Seal the box when all required items are packed and no extras are present

## Retrieved Lessons
- **multi-select-gb06-r04**: When "gift_wrap" is true, "e" (Decorative ribbon) is required.
- **multi-select-gb06-r20**: When "gift_wrap" is true, "a" (Tea) and "b" (Cookies) are required.
- **attribute-driven-packing**: Packs items based on order attributes when their conditions are met.

## Execution Checklist
1. Check if "gift_wrap" is true (current order: true)
2. Pack "a" (Tea) if required by the policy
3. Pack "b" (Cookies) if required by the policy
4. Pack "e" (Decorative ribbon) if required by the policy
5. Ensure exactly one unit of each required item and no extras
6. Call seal() when the box contains exactly the required items

## Cautions
- Only pack items explicitly required by the policy when their conditions are met
- Do not include items that are not required by the policy
- Current observations and environment feedback always override this skill