# Gift Box Packing Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, gift_wrap, first_order, courier, member) and seal the box with no extraneous items.

## Possible Strategies
1. Evaluate order attributes: courier=true, gift_wrap=true, member=true, birthday=false, first_order=false
2. Determine required items based on attribute combinations:
   - Decorative ribbon (e) & Coaster (y) required for gift_wrap=true
   - Extra cushioning pad (f) required for courier=true
   - Brand sticker (x) required for member=true
   - Tasting sample (d) required for gift_wrap=true (confirmed in R02, R10)
3. Pack one unit of each required item
4. Seal the box with no additional items

## Retrieved Lessons
- Gift wrap (gift_wrap=true) requires decorative ribbon (e), coaster (y), and tasting sample (d)
- Courier (courier=true) requires extra cushioning pad (f)
- Member (member=true) requires brand sticker (x)
- First_order and birthday attributes are not active in this profile
- Always verify against the latest attribute combinations and historical trajectories

## Execution Checklist
- Check order attributes: courier=true, gift_wrap=true, member=true
- Confirm required items: d (tasting sample), e (decorative ribbon), y (coaster), f (extra cushioning pad), x (brand sticker)
- Execute pack(d), pack(e), pack(y), pack(f), pack(x) in any order
- Reserve final call for seal() to ensure correct contents
- Verify box contains exactly the required items (no extras, no omissions)

## Cautions
- Assume attribute combinations may require multiple items
- Avoid adding items not explicitly required by attributes
- Reserve final seal call to ensure correct contents
- Verify against historical trajectories for attribute-specific rules

Current observations and environment feedback always override this skill.