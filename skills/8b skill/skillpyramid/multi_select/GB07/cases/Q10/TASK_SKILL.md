# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each shelf item required by the order attributes and seal the box when all conditions are met.

## Possible Strategies
1. Evaluate items against order attributes using conditional inclusion rules
2. Pack items based on:
   - Birthday (true) → Birthday card (item c)
   - Member (true) → Tea (item a)
   - Courier (true) → Extra cushioning pad (item f)
3. Exclude items not required by current attributes (gift_wrap is false)
4. Verify no extra items are included before sealing

## Retrieved Lessons
- Use conditional-item-inclusion for attribute-based item selection
- Birthday card (c) is required when birthday is true
- Tea (a) is required for members (member = true)
- Extra cushioning pad (f) is required for courier deliveries (courier = true)
- Tasting sample (d), decorative ribbon (e), brand sticker (x), and coaster (y) are never required in this profile

## Execution Checklist
- Check birthday attribute: true → pack item c
- Check member attribute: true → pack item a
- Check courier attribute: true → pack item f
- Confirm no other items are in the box
- Reserve one call to seal the box

## Cautions
- Assumes correct mapping of items to attributes
- No commands available for execution
- Verify items a, c, and f are the only ones in the box before sealing
- Current observation shows gift_wrap is false, so exclude items dependent on this attribute

Current observations and environment feedback always override this skill.