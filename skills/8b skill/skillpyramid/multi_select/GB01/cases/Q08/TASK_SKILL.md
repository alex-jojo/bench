# Gift Box Packing Based on Birthday Attribute

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box when the birthday attribute is true, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Identify Required Items**: 
   - **Item c (Birthday card)**: Required if `birthday` is true (confirmed by historical patterns).
   - **Item d (Tasting sample)**: Always included when `birthday` is true (per trajectory R06).
2. **Avoid Extras**: 
   - Exclude items not tied to the birthday attribute (e.g., `a`, `b`, `f`, `x`, `y` unless explicitly required by other attributes).
3. **Seal the Box**: 
   - Only call `seal()` after confirming the box contains exactly `c` and `d` with no additional items.

## Retrieved Lessons
- **Birthday Card (c)**: Mandatory for `birthday=true` (confirmed in R06, R17, and general rules).
- **Tasting Sample (d)**: Always included in birthday profiles (R06, R17).
- **Avoid Unneeded Items**: Extra packs (e.g., `a`, `b`, `f`, `x`, `y`) risk task failure (R06, R11).

## Execution Checklist
- **Check Attributes**: Confirm `birthday=true`, `gift_wrap=false`, `first_order=false`, `member=false`, `courier=false`.
- **Pack Items**:
  - `pack("c")` (Birthday card) - Required for birthday.
  - `pack("d")` (Tasting sample) - Always included for birthday.
- **Seal**: Call `seal()` only after confirming the box contains exactly `["c", "d"]` and no other items.

## Cautions
- **No Extra Items**: Adding items not tied to birthday (e.g., `a`, `b`, `f`, `x`, `y`) may cause task failure.
- **Attribute Conflicts**: If other attributes (e.g., `gift_wrap`, `member`) change, update the packing list accordingly.
- **Seal Only Once**: Reserve one call to seal; do not seal prematurely.

Current observations and environment feedback always override this skill.