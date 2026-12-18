# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift packaging based on order attributes and execute the packing process.

## Possible Strategies
1. Identify required items using attribute-based rules
2. Pack one unit of each required item
3. Seal the box with exactly the required items

## Retrieved Lessons
- Birthday card (c) is required when birthday is true
- Decorative ribbon (e) and Coaster (y) are required when gift_wrap is true
- Cookies (b) and Tea (a) are required for first_order
- Tasting sample (d) may require gift_wrap true (confirmed in R02, R10)
- No item is required unless explicitly stated by attribute combinations

## Execution Checklist
- Verify birthday, first_order, and gift_wrap attributes are true
- Pack one unit of each required item: a, b, c, d, e, y
- Reserve one call to seal the box
- Confirm box contains exactly the required items with no extras

## Cautions
- Do not assume items are required based on name alone
- Verify all required items are included and no extras are added
- Reserve one call for sealing
- Historical records show conflicting evidence for tasting sample (d) requirements

Current observations and environment feedback always override this skill.