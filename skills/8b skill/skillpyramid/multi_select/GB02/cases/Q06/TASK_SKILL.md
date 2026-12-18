# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to pack based on order attributes like gift_wrap, member, and other flags, then pack and seal the box correctly.

## Possible Strategies
1. **Check `gift_wrap`**: If true, pack `e` (Decorative ribbon) and `f` (Extra cushioning pad) based on historical patterns.
2. **Check `member`**: If true, pack `a` (Tea) and `b` (Cookies) as part of member benefits.
3. **Avoid packing** items not explicitly required by the above conditions (e.g., `c`, `d`, `x`, `y`).
4. **Seal** the box only when it contains exactly the required items (no extras).

## Retrieved Lessons
- **Conditional-item-inclusion**: Use `gift_wrap` to include `e`, `member` to include `a` and `b`.
- **multi-select-gb02-r09**: When `gift_wrap` is true, include `f` (Extra cushioning pad).
- **multi-select-gb02-r15**: Exclude `c` (Birthday card) and `d` (Tasting sample) since `birthday` and `first_order` are false.

## Execution Checklist
- **Check `gift_wrap` is true**: Pack `e` (Decorative ribbon) and `f` (Extra cushioning pad).
- **Check `member` is true**: Pack `a` (Tea) and `b` (Cookies).
- **Verify no other items are included**: Ensure `c`, `d`, `x`, `y` are excluded.
- **Seal the box**: Only after confirming the box contains exactly `a`, `b`, `e`, and `f`.

## Cautions
- **Do not include** `c` (Birthday card) or `d` (Tasting sample) since `birthday` is false and `first_order` is false.
- **Avoid adding** `x` (Brand sticker) or `y` (Coaster) unless explicitly required by untested conditions.
- **Reserve one call** to seal the box after all required items are packed.

Current observations and environment feedback always override this skill.