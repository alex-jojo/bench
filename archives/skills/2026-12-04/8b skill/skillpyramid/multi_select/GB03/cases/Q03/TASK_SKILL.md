# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill integrates attribute-based rules to ensure exact item quantities with no unneeded items.

## Possible Strategies
1. Evaluate shelf items against order attributes (birthday, member, first_order)
2. Pack required items based on attribute combinations
3. Seal the box only when it contains exactly the required items

## Retrieved Lessons
- **Core items** (a, b) are always required
- **Birthday** (true) requires item c
- **First_order** (true) requires items b and d
- **Member** (true) requires item a
- **Gift_wrap** (false) excludes items dependent on this attribute
- **Courier** (false) excludes item f

## Execution Checklist
- **Check order attributes**: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
- **Pack item a (Tea)** - Required for member=true
- **Pack item b (Cookies)** - Required for first_order=true
- **Pack item c (Birthday card)** - Required for birthday=true
- **Pack item d (Tasting sample)** - Required for first_order=true
- **Verify box contents**: Must contain exactly [a, b, c, d] with no extras
- **Call seal()** - Only when box contains precisely the required items

## Cautions
- Do not pack items e, f, x, or y under these conditions
- Ensure exactly one unit of each required item
- Validate no unneeded items are included
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.