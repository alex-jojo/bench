# Gift Box Packing for Birthday & First-Order Profiles

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for customers with `birthday: true` and `first_order: true` using conditional rules for standard and profile-specific items.

## Possible Strategies
1. Use conditional rules to identify required items based on `birthday` and `first_order` attributes
2. Pack each required item exactly once
3. Seal the box only when all required items are present

## Retrieved Lessons
- multi-select-gb05-r15: Birthday triggers card inclusion, first_order triggers tasting sample and coaster
- multi-select-gb05-r05: Exactly one unit of required items must be packed
- multi-select-gb05-r13: Profile-specific item rules for birthday and first_order

## Execution Checklist
1. Confirm order attributes: `birthday: true`, `first_order: true`, `gift_wrap: false`, `member: false`, `courier: false`
2. Pack **c (Birthday card)** based on `birthday: true`
3. Pack **d (Tasting sample)** based on `first_order: true`
4. Avoid packing **y (Coaster)** since `gift_wrap: false`
5. Ensure no other items are added (a, b, e, f, x, y)
6. Seal the box only when items c and d are present exactly once

## Cautions
- Avoid adding items not required by current attributes (e.g., y when gift_wrap is false)
- Ensure no duplicate items in final box
- Confirm seal is called only when all required items are present

Current observations and environment feedback always override this skill.