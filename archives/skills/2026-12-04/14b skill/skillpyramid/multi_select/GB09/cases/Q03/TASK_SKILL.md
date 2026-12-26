# Gift Box Packing for Profile-04 (birthday, first_order, member)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box for a customer with birthday=true, first_order=true, and member=true attributes using the store's fixed packing policy.

## Possible Strategies
1. Identify items required by first_order attribute (Tea, Cookies)
2. Identify items required by birthday attribute (Birthday card)
3. Confirm no other attributes (member, courier, gift_wrap) require additional items
4. Pack exactly one unit of each required item
5. Seal the box without any extra items

## Retrieved Lessons
- **multi-select-gb09-r16**: Confirmed that first_order=true requires Tea (a) and Cookies (b). Other items (c-f, x-y) are not required when birthday=false, member=false.
- **multi-select-gb09-r19**: Confirmed that birthday=true requires Birthday card (c). Other items like d (tasting sample) are not required when gift_wrap=false.
- **multi-select-gb09-r18**: Confirmed that first_order=true requires Tea (a) and Cookies (b). No evidence of member=true affecting item requirements.

## Execution Checklist
1. Use `pack("a")` to include Tea (required by first_order=true)
2. Use `pack("b")` to include Cookies (required by first_order=true)
3. Use `pack("c")` to include Birthday card (required by birthday=true)
4. Avoid packing any other items (d-f, x-y) as they are not required under these attributes
5. Call `seal()` only after exactly three items (a, b, c) are packed with no duplicates

## Cautions
- Strictly follow the two-attribute maximum rule per item (no item requires more than two attributes)
- Do not assume courier or gift_wrap implications as they are false in this profile
- Verify that no duplicate items are packed (each required item must appear exactly once)
- The member=true attribute has no known impact on item requirements based on available data

Current observations and environment feedback always override this skill.