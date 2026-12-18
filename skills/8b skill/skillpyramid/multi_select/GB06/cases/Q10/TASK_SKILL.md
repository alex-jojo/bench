# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Check order attributes: birthday=true, courier=true, member=true
2. Apply packing rules to select required items:
   - Birthday card (c) required for birthday=true
   - Tasting sample (d) required for member=true
   - Tea (a) required for member=true
   - Extra cushioning pad (f) required for courier=true
   - Brand sticker (x) required for member=true
3. Avoid adding unneeded items like coaster (y) without explicit requirements

## Retrieved Lessons
- Birthday card (c) is required for birthday=True
- Tasting sample (d) is required for member=True
- Tea (a) is required for member=True
- Extra cushioning pad (f) is required for courier=True
- Brand sticker (x) is required for member=True
- Coaster (y) remains uncertain and is excluded without explicit requirements

## Execution Checklist
- Verify birthday=True → pack c
- Verify member=True → pack d, a, x
- Verify courier=True → pack f
- Confirm no other items (like y) are added
- Reserve one call to seal the box after all required items are packed

## Cautions
- Coaster (y) may require additional verification for untested attribute combinations
- Ensure no item is packed more than once
- Sealing must occur only when the box contains exactly the required items

Current observations and environment feedback always override this skill.