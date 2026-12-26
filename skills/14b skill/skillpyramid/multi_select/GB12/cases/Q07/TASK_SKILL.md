# Gift Box Attribute Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (courier: true, gift_wrap: true) using strict validation rules.

## Possible Strategies
Evaluate each shelf item against attribute-based inclusion rules, then pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **multi-select-gb12-r09**: Attribute-based inclusion checks for courier/gift wrap profiles show that `f` (Extra cushioning pad) is required when `courier=true`.
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation confirms `e` (Decorative ribbon) is required when `gift_wrap=true`.

## Execution Checklist
1. Check order attributes: `courier=true` and `gift_wrap=true`
2. Apply inclusion rules:
   - Include `e` (Decorative ribbon) because `gift_wrap=true`
   - Include `f` (Extra cushioning pad) because `courier=true`
   - Exclude all other items (no other attributes apply)
3. Pack one unit of `e` and `f` using `pack(item)`
4. Ensure no unneeded items are present in the box
5. Call `seal()` only when exactly two items (`e` and `f`) are present

## Cautions
- Do not assume item requirements based on names alone; follow policy that items may depend on up to two attributes
- Verify attribute conditions explicitly before packing
- Sealing must occur only after all required items are included and no extras exist

Current observations and environment feedback always override this skill.