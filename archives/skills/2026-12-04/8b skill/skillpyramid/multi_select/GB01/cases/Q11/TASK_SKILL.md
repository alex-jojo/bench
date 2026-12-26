# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like gift wrapping, courier delivery, and member status.

## Possible Strategies
1. **Evaluate attributes**: Check `gift_wrap`, `courier`, and `member` values.
2. **Conditional inclusion**:
   - Pack `e` (Decorative ribbon) and `f` (Extra cushioning pad) if `gift_wrap` is true.
   - Pack `f` (Extra cushioning pad) if `courier` is true.
   - Pack `b` (Cookies) if `member` is true (as member benefits).
3. **Avoid extras**: Ensure no unneeded items are added.
4. **Seal** the box only after confirming exact item counts match required rules.

## Retrieved Lessons
- **Gift wrapping rules**: When `gift_wrap` is true, include `e` (ribbon) and `f` (padding) based on historical patterns (R02, R12, R16).
- **Courier requirement**: Always include `f` (padding) for courier delivery (R02, R10).
- **Member benefits**: Include `b` (Cookies) for active members (R02, R16).

## Execution Checklist
- **Check attributes**: Confirm `gift_wrap` = true, `courier` = true, `member` = true.
- **Pack required items**:
  - `pack("e")` for decorative ribbon (gift_wrap = true)
  - `pack("f")` for cushioning pad (courier = true)
  - `pack("b")` for member benefit (member = true)
- **Verify counts**: Ensure exactly one unit of each required item.
- **Seal**: Call `seal()` when box contains only required items and no extras.

## Cautions
- **Avoid overpacking**: Do not add items not tied to current attributes (e.g., `a`, `c`, `d`, `x`, `y`).
- **Reserve one call**: Leave one tool call for sealing.
- **Attribute conflicts**: If multiple rules apply, prioritize explicit conditions (e.g., `courier` > `member` for `f`).

Current observations and environment feedback always override this skill.