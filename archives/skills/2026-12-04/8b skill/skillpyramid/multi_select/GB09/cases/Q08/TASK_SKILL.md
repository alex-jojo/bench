# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box.

## Possible Strategies
1. Analyze order attributes (courier, member, etc.)
2. Determine required shelf items based on attribute combinations
3. Pack each required item exactly once
4. Seal the box when all required items are included and no extras exist

## Retrieved Lessons
- **Courier requirement**: When `courier` is true, always pack item `f` (Extra cushioning pad) via [pack-f-if-courier].
- **Member benefits**: When `member` is true, pack items `a` (Tea) and `b` (Cookies).
- **Courier-specific items**: When `courier` is true, pack item `d` (Tasting sample).
- **Birthday exclusion**: When `birthday` is false, exclude item `c` (Birthday card).
- **Gift wrap conditions**: Items like `e` (Decorative ribbon) and `y` (Coaster) are only required if `gift_wrap` is true, which is not the case here.

## Execution Checklist
1. **Check courier status**: 
   - If `courier` is true (current order: true), call `pack("f")` for extra cushioning pad.
2. **Check member status**: 
   - If `member` is true (current order: true), call `pack("a")` and `pack("b")` for Tea and Cookies.
3. **Check courier again**: 
   - If `courier` is true (current order: true), call `pack("d")` for Tasting sample.
4. **Verify birthday status**: 
   - Since `birthday` is false (current order: false), skip `c` (Birthday card).
5. **Confirm gift wrap status**: 
   - Since `gift_wrap` is false (current order: false), skip `e` (Decorative ribbon) and `y` (Coaster).
6. **Seal the box**: 
   - Call `seal()` only after confirming the box contains exactly `a`, `b`, `d`, and `f` with no extras.

## Cautions
- **Attribute interactions**: Ensure no conflicting rules override required items (e.g., `d` is required for courier regardless of `first_order`).
- **No extra items**: Avoid adding items like `x` (Brand sticker) or `y` (Coaster) unless explicitly required by attributes.
- **Sealing condition**: Only call `seal()` when the box contains exactly the required items (`a`, `b`, `d`, `f`) and no others.

Current observations and environment feedback always override this skill.