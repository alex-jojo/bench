# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack a gift box based on order attributes (birthday, courier, first_order, gift_wrap, member) and shelf item availability.

## Possible Strategies
1. Evaluate each shelf item against order attributes using conditional rules
2. Pack one unit of each required item based on attribute combinations
3. Seal the box after confirming exact item requirements

## Retrieved Lessons
- Use conditional-item-inclusion rules for base item requirements
- Add unique rules for first_order profile (pack Tea)
- Exclude items not required by any attribute (e.g., Coaster)
- Ensure no duplicate items beyond attribute requirements

## Execution Checklist
- Check if birthday is true → pack Birthday card (c)
- Check if gift_wrap is true → pack Decorative ribbon (e) and Brand sticker (x)
- Check if courier is true → pack Extra cushioning pad (f)
- Check if member is true → pack Cookies (b) and Tea (a)
- Check if first_order is true → pack Tasting sample (d)
- Verify no unneeded items are packed (e.g., Coaster y)
- Reserve one call to seal the box after confirming exact requirements

## Cautions
- Assume items are required by at most two attributes
- Avoid adding extra copies of required items
- Reserve one call for sealing operation
- Verify final box contents match required items exactly
- Do not include items like y (Coaster) which are never required

Current observations and environment feedback always override this skill.