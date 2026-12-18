# Gift Box Conditional Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift box when the customer is a store member and gift wrapping is requested.

## Possible Strategies
1. **Identify Required Items**: Based on `gift_wrap: true` and `member: true`, include items that are conditionally required for gift wrapping.
2. **Pack Items**: Use the `pack(item)` tool for each required item.
3. **Seal the Box**: Confirm the box contains exactly the required items and call `seal()`.

## Retrieved Lessons
- **Conditional Inclusion for Gift Wrap**: When `gift_wrap` is true, include `e` (Decorative ribbon), `a` (Tea), `b` (Cookies), and `d` (Tasting sample). Exclude `y` (Coaster) under these conditions.
- **Member Attribute**: While `member: true` is noted, no explicit rules link membership to item inclusion. Focus on `gift_wrap`-dependent items.
- **Avoid Overlap**: Ensure no extraneous items (e.g., `c`, `f`, `x`) are included unless explicitly required by other rules.

## Execution Checklist
- **Check Gift Wrap Status**: Confirm `gift_wrap: true` to include conditional items.
- **Pack Required Items**:
  - `e` (Decorative ribbon) for gift wrapping.
  - `a` (Tea), `b` (Cookies), and `d` (Tasting sample) as per gift wrap rules.
- **Verify Box Contents**: Ensure the box contains only `a`, `b`, `d`, and `e` with no duplicates or missing items.
- **Seal the Box**: Call `seal()` only after confirming the correct composition.

## Cautions
- **No Member-Specific Rules**: The `member: true` attribute does not directly influence item inclusion; focus on `gift_wrap`-dependent logic.
- **Avoid Extra Items**: Do not include `c` (Birthday card), `f` (Extra cushioning pad), or `x` (Brand sticker) unless explicitly required by other rules.
- **Final Verification**: Always confirm the box contains exactly one unit of each required item before sealing.

Current observations and environment feedback always override this skill.