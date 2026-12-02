# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift boxes based on order attributes (gift_wrap, member, courier) using conditional logic, then pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate order attributes: `gift_wrap=true`, `member=true`, `courier=true`
2. Apply conditional rules from `conditional-item-inclusion` to determine required items:
   - `gift_wrap=true` → include `a`, `b`, `e`, `f`
   - `member=true` → include `x`
   - `courier=true` → include `f`, `y` (but `f` already included)
3. Pack exactly one unit of each required item: `a`, `b`, `e`, `f`, `x`, `y`
4. Seal the box after confirming no extra items are present

## Retrieved Lessons
- **conditional-item-inclusion**: 
  - `gift_wrap=true` requires `a`, `b`, `e`, `f`
  - `member=true` requires `x`
  - `courier=true` requires `f`, `y` (but `f` is already included)
- **multi-select-gb10-r16**: 
  - Use attribute-based rules to determine item inclusion
  - Ensure no unneeded items are added
- **multi-select-gb10-r18**: 
  - Profile-specific rules for `courier` and `gift_wrap` interactions

## Execution Checklist
- **Check order attributes**: Confirm `gift_wrap=true`, `member=true`, `courier=true`
- **Determine required items**:
  - `a` (Tea) - Always required for gift wrap
  - `b` (Cookies) - Required for gift wrap and first orders
  - `e` (Ribbon) - Required for gift wrap
  - `f` (Cushioning pad) - Required for gift wrap and courier
  - `x` (Brand sticker) - Required for members
  - `y` (Coaster) - Required for courier
- **Pack items**: Call `pack(a)`, `pack(b)`, `pack(e)`, `pack(f)`, `pack(x)`, `pack(y)`
- **Seal box**: Call `seal()` only after confirming the box contains exactly these items

## Cautions
- Ensure no extra items are added (e.g., avoid adding `c` for birthdays or `d` for first orders)
- Verify all required items are included based on the fixed packing policy
- Do not call `seal()` until the box contains exactly the required items with no omissions or extras
- The order of packing does not affect success, but reserve one call for sealing
Current observations and environment feedback always override this skill.