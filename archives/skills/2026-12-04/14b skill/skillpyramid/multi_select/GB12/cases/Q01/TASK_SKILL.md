# Gift Box Policy Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on order attributes and the store's fixed packing policy, then pack and seal the box accordingly.

## Possible Strategies
1. Evaluate each shelf item against the packing policy using order attributes
2. Prioritize birthday-related checks from retrieved skills
3. Pack required items and seal the box according to policy

## Retrieved Lessons
- **multi-select-gb12-r07**: Birthday card (item c) is conditionally included based on the `birthday` attribute
- **multi-select-gb12-r03**: Items a, b, d are packed when `first_order` is true, and item f when `courier` is true
- **multi-select-gb12-r20**: Items b, d, e, f, x are conditionally packed based on `first_order`, `gift_wrap`, `courier`, and `member` attributes

## Execution Checklist
1. Confirm all order attributes are false (birthday: false, member: false, first_order: false, gift_wrap: false, courier: false)
2. Evaluate each shelf item against the packing policy:
   - No items are required when all attributes are false
   - No conditional requirements are met (e.g., first_order, courier, birthday)
3. Pack no items (box remains empty)
4. Seal the box with `seal()` since it contains exactly zero required items and no extraneous items

## Cautions
- Policy details are not explicitly defined in the task context
- Relies on retrieved skills' birthday card logic, which is not applicable when `birthday` is false
- May require additional attribute checks beyond birthday if other attributes were true

Current observations and environment feedback always override this skill.