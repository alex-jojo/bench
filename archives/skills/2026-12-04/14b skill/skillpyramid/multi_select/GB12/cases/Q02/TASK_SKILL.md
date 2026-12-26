# Gift Box Packing for Birthday & First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for orders where `birthday: true` and `first_order: true`, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use `check-birthday-include-c` to conditionally add the Birthday card (c) when `birthday: true`.
2. Pack items a (Tea), b (Cookies), and d (Tasting sample) based on `first_order: true`.
3. Verify no extraneous items are included (e.g., e, f, x, y).

## Retrieved Lessons
- **check-birthday-include-c**: Confirms item `c` (Birthday card) is added only when `birthday: true`.
- **multi-select-gb12-r07**: Defines that `first_order: true` requires items a, b, and d.
- **multi-select-gb12-r03**: Emphasizes exact unit packing and verification of required items.

## Execution Checklist
1. Confirm `birthday: true` and `first_order: true` from the order slip.
2. Pack item `c` (Birthday card) using `pack("c")` if `birthday: true`.
3. Pack items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) using `pack("a")`, `pack("b")`, and `pack("d")` if `first_order: true`.
4. Ensure no other items (e.g., `f`, `x`, `y`) are packed.
5. Call `seal()` only when the box contains exactly one unit of items `a`, `b`, `c`, and `d` with no extras.

## Cautions
- Do not include items unrelated to `birthday` or `first_order` (e.g., `e`, `f`, `x`, `y`).
- Ensure `seal()` is called only after all required items are packed and no duplicates exist.
- This skill assumes no conflicts between `birthday` and other attributes like `gift_wrap` or `courier`.

Current observations and environment feedback always override this skill.