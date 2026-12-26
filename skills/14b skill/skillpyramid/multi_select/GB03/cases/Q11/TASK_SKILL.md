# Gift Box Conditional Pack

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (birthday, gift_wrap, courier, member, first_order) using conditional logic, then seal the box.

## Possible Strategies
1. Use conditional-item-inclusion logic to determine required items based on order attributes.
2. Pack each required item exactly once.
3. Seal the box only when all required items are included and no unneeded items are present.

## Retrieved Lessons
- **conditional-item-inclusion**: Includes item `e` (Decorative ribbon) when `gift_wrap` is true, and item `f` (Extra cushioning pad) when `courier` is true.
- **multi-select-gb03-r09**: Excludes item `y` (Coaster) when `first_order` is false, even with `member` and `gift_wrap` true.
- **multi-select-gb03-r20**: Requires items `a`, `b`, and `d` only when `member` and `first_order` are both true (not applicable here as `first_order` is false).

## Execution Checklist
1. Check order attributes: `gift_wrap` is true → include `e` (Decorative ribbon).
2. Check `courier` is true → include `f` (Extra cushioning pad).
3. Check `birthday` is false → exclude `c` (Birthday card).
4. Check `first_order` is false → exclude `a`, `b`, and `d`.
5. Ensure no other items (x, y) are included unless explicitly required.
6. Pack `e` and `f` once each.
7. Seal the box when exactly these two items are present.

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" is not required when `birthday` is false).
- Avoid including items like `y` (Coaster) unless explicitly required by the current profile.
- The `member` status alone does not require additional items unless combined with `first_order` (which is false here).

Current observations and environment feedback always override this skill.