# Gift Box Packing Policy for Gift Wrap Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion rules for gift boxes when gift_wrap is true, leveraging shared logic for core item selection.

## Possible Strategies
1. Verify order attributes: gift_wrap=true, birthday=false, first_order=false, member=false
2. Identify required items based on:
   - gift_wrap=true requires e (Decorative ribbon)
   - gift_wrap=true requires a (Tea) and b (Cookies) per profile-specific rules
3. Pack exactly one unit of each required item
4. Reserve final call to seal the box

## Retrieved Lessons
- From conditional-item-inclusion: gift_wrap=true requires e (Decorative ribbon)
- From multi-select-gb02-r01: gift_wrap=true requires a (Tea) and b (Cookies)
- From multi-select-gb02-r04: first_order and gift_wrap both true would require d (Tasting sample), but first_order is false here

## Execution Checklist
- Confirm gift_wrap is true (current observation: gift_wrap=true)
- Pack item e (Decorative ribbon) for gift wrapping
- Pack item a (Tea) as required by gift_wrap=true
- Pack item b (Cookies) as required by gift_wrap=true
- Verify no other items (c, d, f, x, y) are included
- Reserve one call to seal the box with exactly a, b, e

## Cautions
- Do not include items not explicitly required by the active attributes
- Verify against fixed policy, not just attribute names
- Reserve final call for sealing to ensure correct item count
- Avoid adding extra copies or unneeded items like c (Birthday card) or f (Extra cushioning pad)

Current observations and environment feedback always override this skill.