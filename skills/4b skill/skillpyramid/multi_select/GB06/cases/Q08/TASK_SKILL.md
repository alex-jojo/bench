# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs items according to specific order attributes when their conditions are met.

## Possible Strategies
1. **Evaluate each shelf item against the order's attributes** (birthday, first_order, gift_wrap) to determine inclusion.
2. **Pack exactly one unit of each required item** based on the intersection of up to two attributes.
3. **Seal the box** only when all required items are included and no extras are present.

## Retrieved Lessons
- **attribute-driven-packing**: Determines item inclusion based on attributes.
- **multi-select-gb06-r04**: c (Birthday card) is required when birthday is true; e (Decorative ribbon) is required when gift_wrap is true; x (Brand sticker) is required when courier is true.
- **multi-select-gb06-r20**: a (Tea) and b (Cookies) are required when gift_wrap is true; c (Birthday card) is required when birthday is true; e (Decorative ribbon) is required when gift_wrap is true.

## Execution Checklist
1. **Check order attributes**: 
   - `birthday` is true → pack `c` (Birthday card).
   - `first_order` is true → pack `a` (Tea), `b` (Cookies).
   - `gift_wrap` is true → pack `e` (Decorative ribbon).
2. **Verify required items**:
   - `a`, `b`, `c`, `e` are required based on the current profile.
3. **Pack each required item once** using `pack(item)`.
4. **Seal the box** after confirming exactly one unit of each required item and no extras.

## Cautions
- Do not assume items are required based on attribute names alone; verify against the fixed packing policy.
- Ensure no extra items are packed (e.g., `d`, `f`, `x`, `y` are not required in this case).
- Courier is false, so `x` (Brand sticker) is not required.
- First_order and gift_wrap both true → `a`, `b`, `c`, `e` are required.
- Sealing is only allowed when the box contains exactly the required items.

Current observations and environment feedback always override this skill.