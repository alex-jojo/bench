# Gift Box Packing for First Order Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order customer and seal the box based on order attributes.

## Possible Strategies
1. Use the shared skill to always include Tea (a) and Cookies (b) as base items for first orders.
2. Add the Tasting sample (d) when `first_order` is true.
3. Seal the box only after confirming all required items are included (no extras, no omissions).

## Retrieved Lessons
- **multi-select-gb02-r04**: For first_order, pack Tasting sample (d) as a required item.
- **multi-select-gb02-r06**: First_order requires mandatory Tea (a) and Cookies (b) from the shared skill.
- **multi-select-gb02-r16**: Tea and Cookies are always included for first orders.

## Execution Checklist
1. **Confirm order attributes**: `first_order` is true, `gift_wrap` is false, and other attributes are false.
2. **Pack base items**:
   - Call `pack("a")` for Tea (mandatory for first orders).
   - Call `pack("b")` for Cookies (mandatory for first orders).
3. **Add conditional items**:
   - Call `pack("d")` for Tasting sample (required when `first_order` is true).
4. **Seal the box**:
   - Call `seal()` only when the box contains exactly `a`, `b`, and `d` with no other items.

## Cautions
- Ensure no extra items are added beyond `a`, `b`, and `d`.
- Do not use this skill for orders with `gift_wrap` or other attributes active.
- Verify the box contains exactly one unit of each required item before sealing.
Current observations and environment feedback always override this skill.