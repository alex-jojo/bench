# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack gift boxes based on order attributes, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Evaluate order attributes (courier=true, first_order=true)
2. Apply conditional rules from the shared skill to determine required items
3. Pack exactly one unit of each required item
4. Seal the box with no extra items

## Retrieved Lessons
- Use conditional-item-inclusion skill to determine required items based on:
  - `courier` = true → include f (Extra cushioning pad) and y (Coaster)
  - `first_order` = true → include b (Cookies) and d (Tasting sample)
- Exclude items not triggered by any attribute (a, c, e, x)
- Only pack items from the shelf (a, b, c, d, e, f, x, y)

## Execution Checklist
1. Confirm order attributes: courier=true, first_order=true
2. Pack item b (Cookies) - required by first_order
3. Pack item d (Tasting sample) - required by first_order
4. Pack item f (Extra cushioning pad) - required by courier
5. Pack item y (Coaster) - required by courier
6. Verify box contains exactly [b, d, f, y] before sealing
7. Call seal() when box contains exactly one unit of each required item and no others

## Cautions
- Do not include items not explicitly required by attributes
- Ensure no duplicates or omissions in the final box
- Sealing is only allowed when the box contains exactly the required items
- Adjust for attribute combinations not covered in retrieved skills

Current observations and environment feedback always override this skill.