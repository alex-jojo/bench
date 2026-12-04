# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to store policy using order attributes (birthday, first_order, member) and shelf items, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Evaluate item requirements based on order attributes (birthday, first_order, member)
2. Pack each required item once using pack(item)
3. Seal the box when all requirements are met using seal()

## Retrieved Lessons
- **check-birthday-include-c**: Birthday card (item c) is required when birthday is true
- **multi-select-gb12-r03**: Birthday card inclusion via reuse for similar profiles
- **multi-select-gb12-r07**: Birthday card check integration with first_order and member status

## Execution Checklist
1. Confirm order attributes: birthday=true, first_order=true, member=true
2. Pack item a (Tea) if first_order is true
3. Pack item b (Cookies) if member is true
4. Pack item c (Birthday card) if birthday is true
5. Pack item d (Tasting sample) if first_order is true
6. Ensure no other items (e, f, x, y) are included
7. Call seal() only when exactly one unit of items a, b, c, d are present and no others

## Cautions
- Must avoid adding unneeded items (e.g., e, f, x, y)
- Ensure exactly one unit of each required item (a, b, c, d)
- Verify all policy conditions are met before sealing
- Do not assume additional attribute interactions beyond those explicitly supported by retrieved skills

Current observations and environment feedback always override this skill.