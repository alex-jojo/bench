# Gift Box Packing Rules for First-Order Courier with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes for a first-order courier shipment with gift wrap, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Pack items based on the following rules:
   - **First Order**: Include Tea (a) and Cookies (b)
   - **Courier Delivery**: Include Tasting sample (d) and Extra cushioning pad (f)
   - **Gift Wrap**: Include Decorative ribbon (e)
2. Verify no unneeded items are included
3. Seal the box after confirming all required items are included exactly once

## Retrieved Lessons
- **multi-select-gb11-r04**: First-order customers require Tea (a) and Cookies (b) when gift wrapping
- **multi-select-gb11-r12**: Courier delivery requires Tasting sample (d) and Extra cushioning pad (f)
- **multi-select-gb11-r10**: Gift wrap requires Decorative ribbon (e)

## Execution Checklist
1. **Confirm order attributes**: courier: true, first_order: true, gift_wrap: true
2. **Pack required items**:
   - Pack 'a' (Tea) for first_order: true
   - Pack 'b' (Cookies) for first_order: true
   - Pack 'd' (Tasting sample) for courier: true
   - Pack 'f' (Extra cushioning pad) for courier: true
   - Pack 'e' (Decorative ribbon) for gift_wrap: true
3. **Verify box contents**:
   - Ensure exactly one unit of each required item (a, b, d, f, e)
   - Confirm no other items (c, x, y) are included
4. **Seal the box** when all required items are present and no extras exist

## Cautions
- Assumes attribute-based item inclusion rules from retrieved skills
- Does not include items with untested logic (e.g., brand sticker x, coaster y)
- Verify no additional items are added beyond explicitly required ones
- Adjust if new attributes or item configurations are encountered

Current observations and environment feedback always override this skill.