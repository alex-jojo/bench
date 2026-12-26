# Gift Box Packing for Member's First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift Box Packing with Membership and First Order Profile

## Possible Strategies
Based on retrieved skills, the strategy involves:
1. Identifying required items using profile attributes (member=true, first_order=true)
2. Packing exactly one unit of each required item
3. Sealing the box only when all required items are included and no extras

## Retrieved Lessons
- From multi-select-gb02-r10: Items a (Tea) and b (Cookies) are required when first_order is true. Item y (Coaster) is never required.
- From multi-select-gb02-r06: Items a (Tea) and b (Cookies) are always required for first orders. Item x (Brand sticker) is unneeded for this profile.
- From multi-select-gb02-r15: Items a (Tea) and b (Cookies) are always required. Items c (Birthday card), d (Tasting sample), x (Brand sticker), and y (Coaster) are not required when their conditional attributes (birthday, courier) are false.

## Execution Checklist
1. Confirm profile attributes: first_order=true, member=true, birthday=false, courier=false
2. Pack item a (Tea) exactly once
3. Pack item b (Cookies) exactly once
4. Do not pack items c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), or y (Coaster) as they are not required for this profile
5. Seal the box only when it contains exactly one unit of a and b, and no other items

## Cautions
- Do not assume items are required based on name matching (e.g., "birthday card" is not needed when birthday=false)
- Verify that no extra copies are added beyond one unit per required item
- Ensure sealing is only done after all required items are packed
- Courier delivery (courier=true) would require f (Extra cushioning pad), but it is false in this case

Current observations and environment feedback always override this skill.