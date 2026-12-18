# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for a gift box based on order attributes when gift wrapping is requested, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. Confirm gift_wrap attribute is true (current order profile)
2. Identify required items based on gift_wrap attribute:
   - Decorative ribbon (e) and Coaster (y) are always required for gift wrapping
   - Tasting sample (d) is conditionally required for gift wrapping (confirmed in R02, R10)
3. Verify no other attributes (birthday/member/first_order/courier) influence item requirements for this profile
4. Pack exactly one unit of each required item
5. Seal the box after confirming no unneeded items are included

## Retrieved Lessons
- gift-box-packing-rules confirms decorative ribbon (e) and coaster (y) are required for gift_wrap true
- Tasting sample (d) is explicitly tied to gift_wrap true in R02 and R10
- No other attributes are active (birthday=false, member=false, first_order=false, courier=false)
- Extra cushioning pad (f), cookies (b), tea (a), brand sticker (x), and birthday card (c) are not required for this profile

## Execution Checklist
- Confirm gift_wrap is true (current profile)
- Pack decorative ribbon (e) - 1 unit
- Pack coaster (y) - 1 unit
- Pack tasting sample (d) - 1 unit (confirmed by R02/R10 for gift_wrap true)
- Verify box contains only e, y, d (no extras, no omissions)
- Reserve one call to seal
- Call seal() when box contains exactly the required items

## Cautions
- Do not include items not explicitly tied to gift_wrap true
- Verify tasting sample (d) inclusion based on confirmed rules, not assumptions
- Avoid adding items from other attribute conditions (birthday/member/first_order/courier)
- Ensure no duplicate packs or missing items in the final box

Current observations and environment feedback always override this skill.