# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing based on order attributes (birthday, first_order) with exact item counts and no extraneous items.

## Possible Strategies
1. Identify required items using order profile attributes (birthday, first_order).
2. Pack each required item exactly once.
3. Seal the box only after all required items are included and no unneeded items are present.

## Retrieved Lessons
- **multi-select-gb05-r15**: Confirms "exactly one unit" of required items is mandatory. When `first_order` is true, items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) are required. `x` (Brand sticker) is excluded when `gift_wrap` is false.
- **multi-select-gb05-r12**: Confirms `c` (Birthday card) is required when `birthday` is true. This applies to the current profile where `birthday` is true.
- **multi-select-gb05-r14**: Reinforces that `a`, `b`, and `d` are required when `first_order` is true, aligning with the current order profile.

## Execution Checklist
1. **Check order attributes**:
   - `birthday` is true → Include `c` (Birthday card).
   - `first_order` is true → Include `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
2. **Pack required items**:
   - Use `pack("a")`, `pack("b")`, `pack("c")`, and `pack("d")` to add one unit of each.
   - Avoid packing `x` (Brand sticker) because `gift_wrap` is false.
   - Exclude all other items (`e`, `f`, `y`) as they are not required under current attributes.
3. **Seal the box**:
   - Confirm the box contains exactly one unit of `a`, `b`, `c`, and `d` with no other items.
   - Use `seal()` to finalize the box.

## Cautions
- Do not assume items are required based on name matching attributes (e.g., `c` is not automatically required just because of `birthday` unless explicitly confirmed by policy).
- Ensure no duplicates are present in the final box.
- Verify that all required items are included and no unneeded items are added before sealing.

Current observations and environment feedback always override this skill.