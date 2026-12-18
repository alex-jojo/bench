# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes and seal the box with exact quantities.

## Possible Strategies
1. Analyze order attributes: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false
2. Apply packing rules to select required items:
   - Birthday card (c) - Required for birthday=True
   - Tasting sample (d) - Required for first_order=True or member=True
   - Cookies (b) - Required for first_order=True or gift_wrap=True
   - Tea (a) - Required for first_order=True, gift_wrap=True, or member=True
   - Brand sticker (x) - Required for member=True
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- Birthday card (c) is required for birthday=True
- Tasting sample (d) is required for first_order or member
- Cookies (b) are required for first_order or gift_wrap
- Tea (a) is required for first_order, gift_wrap, or member
- Brand sticker (x) is required for member=True
- Coaster (y) is uncertain and not included in this case

## Execution Checklist
- Verify birthday=True: pack item c
- Verify first_order=True: pack item d, b, a
- Verify member=True: pack item x
- Confirm gift_wrap=False: skip item e
- Confirm courier=False: skip item f
- Pack items a, b, c, d, x in any order
- Call seal() after all required items are packed
- Ensure no additional items (like y) are included

## Cautions
- Do not include coaster (y) when gift_wrap is false
- Verify each item's requirement against attribute conditions
- Reserve one call to seal the box after all required items are packed
- Avoid adding extra copies of required items

Current observations and environment feedback always override this skill.