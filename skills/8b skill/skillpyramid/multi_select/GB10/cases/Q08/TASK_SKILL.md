# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift boxes based on order attributes, pack exactly one unit of each required item, and seal the box when conditions are met.

## Possible Strategies
1. Evaluate order attributes (member, courier) to determine required items
2. Pack exactly one unit of each required item
3. Seal the box only when it contains the correct items

## Retrieved Lessons
- Use conditional-item-inclusion to determine required items based on order attributes
- Include 'x' (Brand sticker) when member is true
- Include 'f' (Extra cushioning pad) and 'y' (Coaster) when courier is true
- Never include unneeded items
- Reserve one call to seal the box

## Execution Checklist
1. Check order attributes: member=true, courier=true
2. Pack 'x' (Brand sticker) for member=true
3. Pack 'f' (Extra cushioning pad) for courier=true
4. Pack 'y' (Coaster) for courier=true
5. Confirm box contains exactly ['x', 'f', 'y']
6. Call seal() when box is correctly packed

## Cautions
- Do not include items not specified by the current attributes
- Verify the box contains exactly the required items before sealing
- This strategy assumes no additional requirements from other attributes
- Adjust for new attributes if they become relevant in future orders

Current observations and environment feedback always override this skill.