# Gift Box Conditional Packing for Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for gift wrap orders, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. Use gift_wrap attribute to determine required items
2. Pack exactly one unit of each required item
3. Seal the box with no extraneous items

## Retrieved Lessons
- From **conditional-item-inclusion**: When `gift_wrap` is true, pack `e` (Decorative ribbon) and `x` (Brand sticker)
- From **multi-select-gb11-r12**: Add unique rule for first_order (not applicable here)
- From **multi-select-gb11-r03**: If `gift_wrap` is true, additionally pack `d` (Tasting sample)

## Execution Checklist
1. **Verify order attributes**: Confirm `gift_wrap` is true (current observation shows it is)
2. **Determine required items**:
   - Pack `e` (Decorative ribbon) for `gift_wrap` = true
   - Pack `x` (Brand sticker) for `gift_wrap` = true
   - Consider packing `d` (Tasting sample) if `gift_wrap` = true (per multi-select-gb11-r03)
3. **Pack items**:
   - Call `pack("e")`
   - Call `pack("x")`
   - If applicable, call `pack("d")`
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly the required items (no extras, no omissions)

## Cautions
- Assumes fixed packing policy rules are correctly applied
- May need adjustment for attribute combinations not covered in retrieved skills
- Avoid packing items like `y` (Coaster) which are never required
- Ensure no unneeded items are included when sealing

Current observations and environment feedback always override this skill.