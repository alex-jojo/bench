# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing for a member with courier delivery and gift wrap, ensuring exactly one unit of required items.

## Possible Strategies
Determine required items based on attributes (member, gift_wrap, courier), pack each once, and seal the box. Use evidence from historical attempts to identify required items.

## Retrieved Lessons
- **multi-select-gb08-r07**: When `first_order` is true, items `a` (Tea) and `b` (Cookies) are required. However, in this profile, `first_order` is false, but items `a` and `b` are still required based on other evidence.
- **multi-select-gb08-r10**: Items `a` (Tea) and `b` (Cookies) are always required. When `courier` is true, item `f` (Extra cushioning pad) is required. When `gift_wrap` is true, item `e` (Decorative ribbon) is required.
- **multi-select-gb08-r11**: Item `e` (Decorative ribbon) is required when `gift_wrap` is true. Item `f` (Extra cushioning pad) is not required in this profile.

## Execution Checklist
1. Evaluate shelf items against current attributes (`member: true`, `gift_wrap: true`, `courier: true`, `birthday: false`, `first_order: false`).
2. Pack item `a` (Tea) once.
3. Pack item `b` (Cookies) once.
4. Pack item `e` (Decorative ribbon) once because `gift_wrap: true`.
5. Pack item `f` (Extra cushioning pad) once because `courier: true`.
6. Verify that the box contains exactly one unit of each required item (`a`, `b`, `e`, `f`) and no other items.
7. Seal the box using `seal()` after confirming the correct items are packed.

## Cautions
- Ensure items are evaluated against up to two attributes; avoid adding items not triggered by current profile attributes (`birthday: false`, `first_order: false`).
- Do not include items `c` (Birthday card), `d` (Tasting sample), `x` (Brand sticker), or `y` (Coaster) as they are not required under the current profile attributes.
- Reserve one call to seal the box after packing all required items.

Current observations and environment feedback always override this skill.