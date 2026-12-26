# Gift Box Packing Policy Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack required items based on order attributes (birthday, member, courier) and seal the box according to the store's fixed packing policy.

## Possible Strategies
1. Evaluate shelf items against policy rules using order attributes
2. Pack required items once each
3. Use shared logic for courier-related cushioning pad (f)
4. Seal box only when complete

## Retrieved Lessons
- "pack-decorative-ribbon-and-cushioning-pad": Adds cushioning pad (f) when courier=true
- "multi-select-gb02-r18": Includes Tea (a), Cookies (b), and Birthday card (c) when birthday=true and member=true

## Execution Checklist
1. Confirm order attributes: birthday=true, member=true, courier=true
2. Pack `a` (Tea) and `b` (Cookies) as required by member=true
3. Pack `c` (Birthday card) because birthday=true
4. Use shared logic to pack `f` (Extra cushioning pad) because courier=true
5. Verify no extra items (d, e, x, y) are included
6. Seal box when exactly one unit of each required item is present

## Cautions
- Must strictly follow policy rules to avoid over/under-packing
- Courier=true requires cushioning pad (f)
- Gift_wrap=false excludes ribbon (e)
- Do not add items not specified by policy rules

Current observations and environment feedback always override this skill.