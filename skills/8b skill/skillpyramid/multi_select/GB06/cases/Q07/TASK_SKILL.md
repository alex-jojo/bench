# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed packing rules to order attributes to identify required items, then pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Use birthday, gift_wrap, member attributes to determine required items
2. Verify shelf inventory contains all required items
3. Pack one unit of each required item in any order
4. Reserve final call to seal the box

## Retrieved Lessons
- Birthday card (c) is required when birthday is true
- Decorative ribbon (e) is required when gift_wrap is true
- Tasting sample (d) is required for first_order or member
- Cookies (b) are required for first_order or gift_wrap
- Tea (a) is required for first_order, gift_wrap, or member
- Brand sticker (x) is required for member
- Coaster (y) is optional and not confirmed by policy

## Execution Checklist
- Check birthday is true → pack c
- Check gift_wrap is true → pack e
- Check member is true → pack x
- Check first_order is false but member is true → pack d
- Check gift_wrap is true → pack b
- Check member is true → pack a
- Confirm all required items are present on shelf
- Pack each item once in any order
- Reserve one call to seal the box

## Cautions
- Do not include coaster (y) unless explicitly required
- Verify all required items are present on the shelf
- Ensure no duplicates or missing items in the box
- Seal only after confirming exact item requirements

Current observations and environment feedback always override this skill.