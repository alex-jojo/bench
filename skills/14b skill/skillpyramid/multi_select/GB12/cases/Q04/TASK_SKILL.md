# Attribute-Based Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday, member, etc.) according to strict validation rules.

## Possible Strategies
1. Evaluate item inclusion rules based on current order attributes
2. Pack exactly one unit of each required item
3. Seal box when all requirements are met

## Retrieved Lessons
- **multi-select-gb12-r09**: Attribute-based inclusion checks for gift box packing show that `c` (Birthday card) is required when `birthday` is true.
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation confirms `c` is required for `birthday=true`, while other items like `a`, `b`, `d`, `e`, `f`, `x`, `y` are not required for this profile.

## Execution Checklist
1. Confirm order attributes: `birthday=true`, `member=true`, `first_order=false`, `gift_wrap=false`, `courier=false`
2. Check inclusion rules:
   - Include `c` (Birthday card) if `birthday=true` ✅
   - Exclude all other items as they depend on `first_order=true`, `gift_wrap=true`, or `courier=true` which are false
3. Pack `c` using `pack("c")`
4. Seal box with `seal()` after verifying only `c` is present

## Cautions
- Do not assume item requirement based on name matching attributes (e.g., "Birthday card" does not automatically imply `birthday=true` is required)
- Ensure only one unit of each required item is packed
- Verify sealing occurs only when all requirements are met (no extra items, exactly one unit of required items)

Current observations and environment feedback always override this skill.