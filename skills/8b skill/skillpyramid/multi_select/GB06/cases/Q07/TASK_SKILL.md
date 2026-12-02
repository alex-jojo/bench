# Gift Box Packing for Birthday and Member Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `birthday` = true, `gift_wrap` = true, and `member` = true, then seal the box.

## Possible Strategies
1. **Identify required items** based on attribute combinations:
   - `c` (Birthday card) required due to `birthday` = true
   - `e` (Decorative ribbon) required due to `gift_wrap` = true (via gift-wrap-decorative-ribbon)
   - `a` (Tea) and `x` (Brand sticker) required due to `member` = true (from multi-select-gb06-r15)
2. **Pack exactly one unit** of each required item using `pack(item)` calls
3. **Seal the box** with `seal()` after confirming no unneeded items are included

## Retrieved Lessons
- **gift-wrap-decorative-ribbon**: Requires `e` when `gift_wrap` = true
- **multi-select-gb06-r04**: Requires `c` when `birthday` = true
- **multi-select-gb06-r15**: Requires `a` and `x` when `member` = true
- **Policy Constraint**: No item is required by default; inclusion depends on at most two attributes

## Execution Checklist
1. **Check current attributes**: Confirm `birthday` = true, `gift_wrap` = true, `member` = true
2. **Pack required items** in any order:
   - `pack("c")` for Birthday card
   - `pack("e")` for Decorative ribbon
   - `pack("a")` for Tea
   - `pack("x")` for Brand sticker
3. **Verify box contents**:
   - Ensure exactly four items: `c`, `e`, `a`, `x`
   - No extra items or omissions
4. **Call seal()** when ready

## Cautions
- **Attribute interactions**: Confirm no other attributes (e.g., `first_order`) influence item inclusion
- **Item exclusions**: Avoid adding `b`, `d`, `f`, `y` unless explicitly required by other attributes
- **Sealing condition**: Only call `seal()` when the box contains exactly the required items with no extras

Current observations and environment feedback always override this skill.