# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes when gift wrapping is requested, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply fixed packing policy to identify required items:
   - Decorative ribbon (e) required if gift_wrap is true
   - Cookies (b) required if gift_wrap is true
   - Tea (a) required if gift_wrap is true
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- Gift wrapping (gift_wrap) is the primary determinant for item inclusion
- Items like cookies (b) and tea (a) are required when gift_wrap is true
- Tasting sample (d) and brand sticker (x) are not required with current attributes
- Coaster (y) inclusion remains uncertain and should be avoided unless explicitly required

## Execution Checklist
- Check order attributes: gift_wrap is true, others are false
- Pack item e (Decorative ribbon) - required by gift_wrap
- Pack item b (Cookies) - required by gift_wrap
- Pack item a (Tea) - required by gift_wrap
- Verify box contains only items e, b, a
- Call seal() when box contains exactly these three items

## Cautions
- Do not include unneeded items like coaster (y) without explicit attribute triggers
- Ensure no item is packed more than once
- Reserve one call to seal the box after all required items are packed
- Current attributes do not trigger secondary requirements for tasting sample (d) or brand sticker (x)

Current observations and environment feedback always override this skill.