# Gift Box Packing Policy for Gift Wrap Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping orders and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Identify required items based on `gift_wrap=true` attribute.
2. Pack exactly one unit of each required item using `pack(item)` calls.
3. Seal the box with `seal()` after confirming no extra items are present.

## Retrieved Lessons
- **Item a (Tea)**: Always required (from multi-select-gb08-r10).
- **Item e (Decorative ribbon)**: Required when `gift_wrap=true` (from multi-select-gb08-r10).
- **Other items**: Not required for `gift_wrap=true` based on historical evidence (multi-select-gb08-r10, multi-select-gb08-r19).

## Execution Checklist
- **Check `gift_wrap` attribute**: Confirm it is `true` (current observation shows `gift_wrap=true`).
- **Pack required items**:
  - Call `pack("a")` for Tea (always required).
  - Call `pack("e")` for Decorative ribbon (required for `gift_wrap=true`).
- **Avoid packing**:
  - Do not include items like `b`, `c`, `d`, `f`, `x`, `y` as they are not required for this profile.
- **Seal the box**: Call `seal()` after packing exactly the required items.

## Cautions
- Ensure no extra items are packed (e.g., avoid adding `e` multiple times or including unneeded items like `d`).
- Reserve one call to seal the box (total calls: 12, use 2 for packing and 1 for sealing).
- Verify the box contains only required items before sealing.

Current observations and environment feedback always override this skill.