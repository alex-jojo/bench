# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for orders with `birthday` and `first_order` attributes true, using attribute-driven inclusion logic.

## Possible Strategies
1. Identify required items based on `birthday` and `first_order` attributes
2. Pack one unit of each required item using `pack(item)` tool
3. Seal the box with `seal()` tool after verifying exact item counts

## Retrieved Lessons
- **Birthday items**: When `birthday` is true, always include:
  - `c` (Birthday card)
  - `e` (Decorative ribbon)
- **First order items**: When `first_order` is true, always include:
  - `d` (Tasting sample)
- **Exclusions**: 
  - `y` (Coaster) is never required when `gift_wrap` is false
  - `f` (Extra cushioning pad) is not required for this profile
  - `x` (Brand sticker) is not required as `member` is false

## Execution Checklist
1. **Check order attributes**: Confirm `birthday` and `first_order` are true
2. **Pack required items**:
   - Call `pack("c")` for Birthday card
   - Call `pack("e")` for Decorative ribbon
   - Call `pack("d")` for Tasting sample
3. **Verify box contents**: Ensure exactly three items with no extras
4. **Seal the box**: Call `seal()` when ready

## Cautions
- Do not include `y` (Coaster) as `gift_wrap` is false
- No additional items may be packed beyond the required three
- Reserve one call to finish with `seal()`

Current observations and environment feedback always override this skill.