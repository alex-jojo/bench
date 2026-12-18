# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes and profile flags, then pack and seal the box correctly.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Determine required shelf items based on profile flags
3. Pack exactly one unit of each required item
4. Seal the box with no extra items

## Retrieved Lessons
- For first_order=true, pack items a (Tea), b (Cookies), and d (Tasting sample) as they are explicitly required for first-time purchases.
- Items c (Birthday card) and e (Decorative ribbon) are conditional on gift_wrap=true and birthday=true, which are both false in this profile.
- Items f (Extra cushioning pad), x (Brand sticker), and y (Coaster) are not required under this profile based on historical records.
- Always verify that the final box contains exactly one unit of each required item and no others.

## Execution Checklist
1. Check order attributes: birthday=false, member=false, first_order=true, gift_wrap=false, courier=false
2. Pack item a (Tea) - required for first_order=true
3. Pack item b (Cookies) - required for first_order=true
4. Pack item d (Tasting sample) - required for first_order=true
5. Confirm box contains only a, b, d (no extras, no omissions)
6. Call seal() when box is correctly packed

## Cautions
- Do not include items c, e, f, x, or y as they are not required for this profile
- Verify that exactly one unit of each required item is present before sealing
- Reserve one call to finish (seal())
Current observations and environment feedback always override this skill.