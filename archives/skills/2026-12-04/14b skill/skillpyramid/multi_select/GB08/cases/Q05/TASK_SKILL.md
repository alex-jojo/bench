# Gift Box Packing with Conditional Requirements

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items conditionally required based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
1. Identify required items by evaluating order attributes.
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are included and no extras are present.

## Retrieved Lessons
- **multi-select-gb08-r07**: Confirmed that items `a` (Tea) and `b` (Cookies) are required when `first_order` is true, but not in this case.
- **multi-select-gb08-r11**: Identified that `e` (Decorative ribbon) is required when `gift_wrap` is true, which applies here.
- **multi-select-gb08-r18**: Confirmed that `e` (Decorative ribbon) is required for `gift_wrap` = true and that other items like `a`/`b` are only required when `first_order` = true.
- **multi-select-gb08-r16**: Highlighted that `c` (Birthday card) is only required when `birthday` = true, which is not the case here.

## Execution Checklist
1. **Check order attributes**:
   - `gift_wrap` is true → Include `e` (Decorative ribbon).
   - `first_order` is false → Exclude `a` (Tea) and `b` (Cookies).
   - `birthday` is false → Exclude `c` (Birthday card).
   - `member` is false → Exclude items dependent on membership (e.g., `x`/`y`).
   - `courier` is false → No impact on item selection in this context.

2. **Pack required items**:
   - Use `pack("e")` to add one unit of `e` (Decorative ribbon).

3. **Verify box contents**:
   - Ensure the box contains exactly one unit of `e` and no other items.
   - Confirm no duplicates or unneeded items (e.g., `a`, `b`, `c`, `f`, `x`, `y`).

4. **Seal the box**:
   - Use `seal()` only after confirming the box meets requirements.

## Cautions
- Avoid adding extra copies of items (e.g., multiple `e` units).
- Do not include items not required by the current order attributes (e.g., `a`, `b`, `c`).
- Verify `gift_wrap` status before including wrapping-related items like `e`.
- Ensure the box is sealed only after all requirements are met.

Current observations and environment feedback always override this skill.