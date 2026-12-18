# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box with no extras.

## Possible Strategies
1. Evaluate order attributes to identify required items
2. Pack one unit of each required item using `pack(item)`
3. Seal the box when it contains exactly the required items

## Retrieved Lessons
- Always include `f` (Extra cushioning pad) regardless of attributes
- Exclude items without explicit attribute-based rules
- Use attribute conditions to determine inclusion of other items

## Execution Checklist
- Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier` are all false
- Pack `f` (Extra cushioning pad) as it is always required
- Do not include other items since no attributes are true
- Call `seal()` after packing exactly one `f`

## Cautions
- Do not assume items are required without explicit attribute rules
- Always verify the box contains only required items before sealing
- This policy assumes no active flags; adjust for different attribute combinations
Current observations and environment feedback always override this skill.