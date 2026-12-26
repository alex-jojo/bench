# Gift Box Conditional Pack

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional rules based on order attributes (courier, gift_wrap, member) and ensure exactly one unit of each required item is included.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier) to determine required items.
2. Use conditional-item-inclusion for items c, e, f based on birthday, gift_wrap, and courier.
3. Check for additional rules (e.g., gift_wrap triggers d) from retrieved skills.
4. Seal the box only when all required items are included and no extras.

## Retrieved Lessons
- **multi-select-gb01-r12**: If gift_wrap is true, include d (Tasting sample) in addition to e (Decorative ribbon).
- **conditional-item-inclusion**: Automatically include c (Birthday card) if birthday is true, e (Decorative ribbon) if gift_wrap is true, and f (Extra cushioning pad) if courier is true.
- **multi-select-gb01-r13**: Avoid including x (Brand sticker) under any conditions.

## Execution Checklist
1. Check order attributes:
   - `courier` is true → include f (Extra cushioning pad).
   - `gift_wrap` is true → include e (Decorative ribbon) and d (Tasting sample).
   - `birthday` is false → exclude c (Birthday card).
   - `first_order` is false → exclude a (Tea) and b (Cookies).
   - `member` is true but `first_order` is false → exclude a and b.
2. Pack items using `pack(item)`:
   - `d` (Tasting sample) for gift_wrap.
   - `e` (Decorative ribbon) for gift_wrap.
   - `f` (Extra cushioning pad) for courier.
3. Ensure no extra copies of any items are added.
4. Seal the box using `seal()` only when all required items (d, e, f) are present and no others.

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" is only included if `birthday` is true).
- Courier delivery may require `f` (Extra cushioning pad) but does not affect other items.
- Gift wrap (`gift_wrap` true) triggers both `e` and `d`, which must be explicitly included.
- Member status alone does not trigger any items unless combined with `first_order`.

Current observations and environment feedback always override this skill.