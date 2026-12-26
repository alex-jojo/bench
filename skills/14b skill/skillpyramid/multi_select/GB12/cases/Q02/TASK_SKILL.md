# Attribute-Based Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday, first_order, etc.) and seal it according to strict validation rules.

## Possible Strategies
Evaluate each shelf item against order attributes to determine inclusion, pack required items once each, then seal when all requirements are met.

## Retrieved Lessons
- **multi-select-gb12-r09**: Attribute-based inclusion checks for gift box packing (e.g., include `c` if `birthday=true`, `a`/`b` if `first_order=true`)
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation of required items against order attributes (e.g., no unneeded items, exactly one unit of each required item)

## Execution Checklist
1. Check order attributes: `birthday=true`, `first_order=true`, `member=false`, `gift_wrap=false`, `courier=false`
2. Evaluate item inclusion based on attributes:
   - Include `c` (Birthday card) because `birthday=true`
   - Include `a` (Tea) and `b` (Cookies) because `first_order=true`
   - Exclude all other items (no rules apply for `d`, `e`, `f`, `x`, `y` under these attributes)
3. Pack one unit of each required item using `pack(item)`
4. Seal the box only when all required items are present and no extras exist using `seal()`

## Cautions
- Do not assume items are required based solely on matching attribute names; verify through explicit policy checks.
- Ensure no extra copies are packed (e.g., only one `a`, one `b`, one `c`).
- Respect the 12-call limit including sealing.

Current observations and environment feedback always override this skill.