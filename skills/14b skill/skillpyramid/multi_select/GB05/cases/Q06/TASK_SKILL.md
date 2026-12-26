# Gift Box Packing for Member Orders with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing with membership and gift wrap attributes according to store policy

## Possible Strategies
1. Evaluate shelf items against order attributes (member=true, gift_wrap=true) to determine required items
2. Pack each required item exactly once
3. Seal box when all required items are packed

## Retrieved Lessons
- multi-select-gb05-r15: Emphasizes exact unit counts and attribute-based item selection
- multi-select-gb05-r17: Highlights member and gift wrap profile considerations
- multi-select-gb05-r12: Focuses on required item determination based on order profile

## Execution Checklist
1. Check order attributes: member=true, gift_wrap=true, birthday=false, first_order=false, courier=false
2. Identify required items based on attributes:
   - a (Tea): Required when member=true (confirmed in multiple episodes)
   - b (Cookies): Required when member=true (confirmed in multiple episodes)
   - e (Decorative ribbon): Required when gift_wrap=true (confirmed in R01)
   - c (Birthday card): Not required (birthday=false)
   - d (Tasting sample): Not required (courier=false)
   - f (Extra cushioning pad): Not required (courier=false)
   - x (Brand sticker): Not required (no confirmed rule for gift_wrap=true)
   - y (Coaster): Not required (no confirmed rule)
3. Pack each required item exactly once using `pack(item)`
4. Seal box using `seal()` only when all required items are packed and no extraneous items are present

## Cautions
- Do not assume items are required based on name matching attributes
- Must strictly follow store policy even if it contradicts intuitive expectations
- Verify item requirements against exactly two attributes per item
- Avoid packing items not confirmed by order attributes (e.g., x, y, d, f, c)

Current observations and environment feedback always override this skill.