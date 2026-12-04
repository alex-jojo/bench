# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items based on order attributes (member, gift_wrap, courier) while adhering to the store's fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against the order attributes using the store's conditional inclusion rules
2. Pack exactly one unit of each required item based on attribute evaluation
3. Seal the box only when all required items are present and no extras are included

## Retrieved Lessons
- From multi-select-gb03-r13: When gift_wrap is true, include decorative ribbon (e)
- From multi-select-gb03-r17: When courier is true, include extra cushioning pad (f)
- From multi-select-gb03-r07: When member is true, include tea (a)

## Execution Checklist
1. Confirm order attributes: member=true, gift_wrap=true, courier=true
2. Pack one unit of tea (a) based on member=true
3. Pack one unit of decorative ribbon (e) based on gift_wrap=true
4. Pack one unit of extra cushioning pad (f) based on courier=true
5. Verify no other items are required by current attributes
6. Seal the box when exactly three items (a, e, f) are present

## Cautions
- Never include items not explicitly required by current attributes (e.g., cookies (b), tasting sample (d))
- Strictly enforce "exactly one unit" per required item
- Courier delivery requires extra cushioning pad (f) even if not explicitly mentioned in other skills
- Do not include birthday card (c) as birthday is false

Current observations and environment feedback always override this skill.