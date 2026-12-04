# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for orders with attributes: birthday = true, courier = true, first_order = true, and gift_wrap = true. Ensure the box contains exactly one unit of each required item and no extras.

## Possible Strategies
1. Use historical data to identify items required by the current order attributes.
2. Pack one unit of each required item in any order.
3. Seal the box only after confirming all required items are included and no extras are present.

## Retrieved Lessons
- **multi-select-gb08-r07**: When `first_order` is true, items `a` (Tea) and `b` (Cookies) are required. Other items like `c` (Birthday card) were packed but not rewarded, indicating they are unneeded in this profile.
- **multi-select-gb08-r10**: When `birthday` is true, item `c` (Birthday card) is required. When `courier` is true, item `f` (Extra cushioning pad) is required. Items `a` and `b` are always required.
- **multi-select-gb08-r17**: When `gift_wrap` is true, item `e` (Decorative ribbon) is required.

## Execution Checklist
1. **Identify required items**:
   - `a` (Tea): Always required (r07, r10).
   - `b` (Cookies): Always required (r07, r10).
   - `c` (Birthday card): Required when `birthday` is true (r10).
   - `e` (Decorative ribbon): Required when `gift_wrap` is true (r17).
   - `f` (Extra cushioning pad): Required when `courier` is true (r10).
   - Exclude all other items (`d`, `x`, `y`, etc.) as they are unneeded in this profile (r07, r10).

2. **Pack one unit of each required item**:
   - Use `pack("a")`, `pack("b")`, `pack("c")`, `pack("e")`, and `pack("f")`.

3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Avoid packing items not explicitly required by the current attributes (e.g., `d`, `x`, `y`).
- Verify that `c` is included due to `birthday` = true, and `e` and `f` are included due to `gift_wrap` = true and `courier` = true, respectively.
- Ensure the box contains no duplicates or missing items before sealing.

Current observations and environment feedback always override this skill.