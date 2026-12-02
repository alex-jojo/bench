# Gift Box Packing for Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for gift wrapping and seal the box when complete.

## Possible Strategies
1. Identify required items based on gift_wrap attribute
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- Always pack decorative ribbon (e) when gift_wrap is true
- Do not pack items not explicitly required by the policy
- Use the pack() function for each required item
- Seal the box only when the final contents match the required item list

## Execution Checklist
1. Check if gift_wrap is true (current value: true)
2. Pack item `e` (Decorative ribbon) as it is required for gift wrapping
3. Verify the box contains exactly one unit of `e`
4. Call seal() when the box contains exactly one unit of `e` and no other items

## Cautions
- Only pack items explicitly required by the policy
- Do not add extra items beyond the required ones
- Ensure the box contains exactly one unit of each required item
- Current environment feedback always overrides this skill