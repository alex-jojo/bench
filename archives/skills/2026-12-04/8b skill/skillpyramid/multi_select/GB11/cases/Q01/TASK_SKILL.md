# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack exactly one unit of required shelf items based on order attributes, ensuring no unneeded items are included.

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine required items
2. Pack one unit of each required item using `pack(item)`
3. Verify box contains exactly required items
4. Seal the box with remaining calls

## Retrieved Lessons
- Use `conditional-item-inclusion` rules for attribute-based item selection
- Exclude items like `y` (Coaster) that are never required
- Assume no overlap between attribute conditions unless explicitly stated
- Reserve one call to finish with `seal()`

## Execution Checklist
- Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier` are all false
- Confirm no active flags mean no conditional items are required
- Verify shelf items `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker) are not required
- Ensure `y` (Coaster) is never packed
- Call `seal()` when box is empty

## Cautions
- Policy depends on order attributes; incorrect attribute values may require different item selections
- Assume no default items are required when no attributes are active
- Do not pack items not specified in conditional rules
- Reserve one call for sealing

Current observations and environment feedback always override this skill.