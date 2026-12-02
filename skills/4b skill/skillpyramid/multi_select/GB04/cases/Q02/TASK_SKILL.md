# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required shelf item based on order attributes (birthday, first_order) and seal it when complete.

## Possible Strategies
1. Identify required items using order attributes:
   - `birthday` → include `c` (Birthday card)
   - `first_order` → include `a` (Tea), `b` (Cookies), `y` (Coaster)
2. Pack one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **multi-select-gb04-r01**: Requires `c` for `birthday`=true, `a`, `b`, `y` for `first_order`=true.
- **attribute-driven-gift-box-packing-pattern**: Confirms `c`, `a`, `b`, `y` as required for `birthday`=true and `first_order`=true.
- **gift-box-packing-attribute-pattern**: Validates that items are required based on up to two attributes.

## Execution Checklist
1. Check order attributes: `birthday`=true, `first_order`=true → require `c`, `a`, `b`, `y`.
2. Pack one unit of each required item:
   - `pack("a")`
   - `pack("b")`
   - `pack("c")`
   - `pack("y")`
3. Verify box contains exactly one unit of each required item (no extras, no missing items).
4. Call `seal()` only when the box meets the exact requirements.

## Cautions
- Do not pack extra items (e.g., `d`, `e`, `f`, `x`).
- Ensure `seal()` is called only after all required items are packed once.
- If the box contains unneeded items or missing required items, the task will fail.
- The policy allows up to two attributes to determine item inclusion, but this profile requires only `birthday` and `first_order`.