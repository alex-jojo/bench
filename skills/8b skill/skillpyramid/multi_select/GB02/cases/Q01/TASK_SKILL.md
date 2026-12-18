# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion rules for gift boxes based on order attributes like first_order and gift_wrap.

## Possible Strategies
1. Analyze order attributes to select required items
2. Pack one unit of each required item
3. Seal the box with exact composition

## Retrieved Lessons
- Use conditional-item-inclusion logic for attribute-based inclusion
- For first_order: always include tea (a) and cookies (b)
- Exclude items not explicitly required by active attributes

## Execution Checklist
- Check if first_order is true (current value: true)
- Check if gift_wrap is true (current value: false)
- Pack tea (a) - required for first_order
- Pack cookies (b) - required for first_order
- Verify no other items are included (e.g., c, e, f, x, y)
- Call seal() when box contains exactly a and b

## Cautions
- Do not include items not explicitly required by active attributes
- Ensure no extra copies or unneeded items are packed
- Reserve one call to finish with seal()

Current observations and environment feedback always override this skill.