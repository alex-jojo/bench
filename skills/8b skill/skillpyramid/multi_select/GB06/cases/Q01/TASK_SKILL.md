# Gift Box Packing Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes when no flags are active, then pack and seal the box.

## Possible Strategies
1. Analyze order attributes to identify applicable packing rules
2. Select shelf items required by the current profile
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- Use canonical rules to merge consistent item inclusion conditions across all observed profiles
- Confirm the box contains exactly one unit of each required item
- Ensure no unneeded items are included unless explicitly required by attribute combinations

## Execution Checklist
- Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
- Verify no attributes are active (all false)
- Determine required items:
  - Birthday card (c): birthday is false → not required
  - Decorative ribbon (e): gift_wrap is false → not required
  - Tasting sample (d): first_order or member is false → not required
  - Cookies (b): first_order or gift_wrap is false → not required
  - Tea (a): first_order, gift_wrap, or member is false → not required
  - Extra cushioning pad (f): courier is false → not required
  - Brand sticker (x): member is false → not required
  - Coaster (y): uncertain, but no attributes require it
- Pack exactly one unit of each required item (none in this case)
- Call seal() when box contains exactly required items (empty in this case)

## Cautions
- Assumes canonical rules apply when no attributes are active
- Coaster (y) may depend on untested attributes
- No defaults: items are required only if explicitly tied to attributes in this policy
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.