# Gift Box Packing Policy Adapter

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to a fixed policy that evaluates item inclusion based on order attributes: birthday, member, first_order, gift_wrap, and courier.

## Possible Strategies
1. Evaluate order attributes against item inclusion rules derived from retrieved skills
2. Pack each required item exactly once
3. Seal the box when all requirements are met

## Retrieved Lessons
- **pack-decorative-ribbon-and-cushioning-pad**: Ribbon (e) is required when gift_wrap is true; cushioning (f) is required when courier is true
- **multi-select-gb02-r18**: Birthday card (c) is required when birthday is true
- **multi-select-gb02-r13**: Tasting sample (d) is required when first_order, member, and courier are all true
- **multi-select-gb02-r10**: Tea (a) and Cookies (b) are required when first_order is true

## Execution Checklist
1. Confirm order attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true
2. Pack **a (Tea)** and **b (Cookies)** based on first_order=true
3. Pack **c (Birthday card)** based on birthday=true
4. Pack **d (Tasting sample)** based on first_order=true, member=true, courier=true
5. Pack **e (Decorative ribbon)** based on gift_wrap=true
6. Pack **f (Extra cushioning pad)** based on courier=true
7. Ensure no other items (x, y, etc.) are included
8. Call `seal()` when exactly one unit of each required item is present

## Cautions
- Do not assume item requirements beyond explicitly stated attribute rules
- Verify all inclusions against policy constraints
- Avoid packing items not explicitly required by the order attributes
- Ensure no extra copies of any item are added

Current observations and environment feedback always override this skill.