# Gift Box Packing Policy (Member + Gift Wrap Profile)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing policy for orders with member=true and gift_wrap=true attributes

## Possible Strategies
Evaluate item eligibility based on order attributes (member, gift_wrap, first_order, birthday, courier) to determine inclusion, pack exactly one unit of required items, and seal the box when all requirements are met.

## Retrieved Lessons
- **multi-select-gb04-r10**: Decorative ribbon (e) is required when gift_wrap is true. Tea (a) and Cookies (b) are required when first_order is true.
- **multi-select-gb04-r02**: Tea (a) and Cookies (b) are required when member is true and first_order is false.
- **multi-select-gb04-r14**: Decorative ribbon (e) is always required when gift_wrap is true.

## Execution Checklist
1. Confirm order attributes: member=true, gift_wrap=true, first_order=false, birthday=false, courier=false
2. Pack **Tea (a)** and **Cookies (b)** because member=true and first_order=false (per multi-select-gb04-r02)
3. Pack **Decorative ribbon (e)** because gift_wrap=true (per multi-select-gb04-r10 and r14)
4. Exclude all other items (c, d, f, x, y) as no evidence shows they are required under these attributes
5. Ensure exactly one unit of each required item (a, b, e) is in the box
6. Call seal() only when the box contains exactly [a, b, e] with no extras

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" is not required when birthday=false)
- Verify no extra copies are added (each required item must appear exactly once)
- Ensure sealing occurs only when all required items are present and no unneeded items are included
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.