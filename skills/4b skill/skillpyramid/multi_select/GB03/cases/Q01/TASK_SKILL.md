# Pack and Seal Gift Box

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box with exactly one unit of each required item based on the order's attributes.

## Possible Strategies
Evaluate each shelf item against the order's attributes to determine if it is required. Pack exactly one unit of each required item and seal the box when complete.

## Retrieved Lessons
- **multi-select-gb03-r15**: Always requires items `a` (Tea) and `b` (Cookies) regardless of attributes.
- **multi-select-gb03-r02**: Requires items `a`, `e`, `f`, and `x` when `courier` is true, but this is not applicable here.
- **multi-select-gb03-r11**: Requires items based on `first_order`, `gift_wrap`, `courier`, or `birthday`, but none are true in this case.

## Execution Checklist
1. **Check order attributes**: All attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) are false.
2. **Pack required items**:
   - `a` (Tea): Always required per multi-select-gb03-r15.
   - `b` (Cookies): Always required per multi-select-gb03-r15.
3. **Seal the box**: Only after confirming the box contains exactly one unit of each required item (`a` and `b`) and no others.

## Cautions
- Assumes no additional items are required beyond those determined by the attributes.
- Overrides any default assumptions about item inclusion.
- No items are required when all attributes are false, except those explicitly always required (e.g., `a` and `b`).

Current observations and environment feedback always override this skill.