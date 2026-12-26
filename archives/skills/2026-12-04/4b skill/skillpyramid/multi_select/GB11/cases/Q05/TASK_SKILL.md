# Attribute-Based Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing and sealing based on order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
1. Evaluate each shelf item against the five attributes to determine if it's required.
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item.

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Use attribute conditions to determine required items.
- **multi-select-gb11-r08**: Gift wrap (true) requires d (Tasting sample) and e (Decorative ribbon).
- **multi-select-gb11-r16**: Gift wrap (true) requires e (Decorative ribbon); first_order (false) excludes a (Tea) and b (Cookies).
- **multi-select-gb11-r19**: Gift wrap (true) requires e (Decorative ribbon); birthday (false) excludes c (Birthday card).

## Execution Checklist
1. Check order attributes: `birthday: false`, `member: false`, `first_order: false`, `gift_wrap: true`, `courier: false`.
2. Pack items required by `gift_wrap: true`:
   - `d` (Tasting sample) - required for gift wrap.
   - `e` (Decorative ribbon) - required for gift wrap.
3. Do not pack items not required by any attribute:
   - `a` (Tea) - excluded due to `first_order: false`.
   - `b` (Cookies) - excluded due to `first_order: false`.
   - `c` (Birthday card) - excluded due to `birthday: false`.
   - `f` (Extra cushioning pad) - no attribute requires it.
   - `x` (Brand sticker) - no attribute requires it.
   - `y` (Coaster) - no attribute requires it.
4. Call `seal()` only after confirming the box contains exactly one unit of each required item (d and e).

## Cautions
- Only pack items explicitly required by the attributes.
- Do not add extra items (e.g., `y` or `c`) when not required.
- Seal the box exactly when all required items are present once.
- Current environment feedback always overrides this skill.