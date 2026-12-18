# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes and profile flags, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. **Identify required items** based on `birthday`, `first_order`, and `gift_wrap` attributes.
2. **Verify item requirements** against the fixed packing policy.
3. **Pack exactly one unit** of each required item.
4. **Seal the box** only when it contains exactly the required items.

## Retrieved Lessons
- **Item a (Tea)**: Always required (confirmed in multiple trajectories).
- **Item b (Cookies)**: Required when `gift_wrap` is false (current profile matches this condition).
- **Item c (Birthday card)**: Required only if `birthday` is true (current profile matches this condition).
- **Item f (Extra cushioning pad)**: Required when `first_order` is true (current profile matches this condition).
- **Items e, d, x, y**: Not required under current profile conditions (member=false, gift_wrap=false, courier=false).

## Execution Checklist
1. **Check order attributes**: Confirm `birthday=true`, `first_order=true`, `gift_wrap=false`.
2. **Pack required items**:
   - Pack `a` (Tea) - Always required.
   - Pack `b` (Cookies) - Required when `gift_wrap` is false.
   - Pack `c` (Birthday card) - Required when `birthday` is true.
   - Pack `f` (Extra cushioning pad) - Required when `first_order` is true.
3. **Avoid packing**:
   - `e` (Decorative ribbon) - Not required when `gift_wrap` is false.
   - `d` (Tasting sample), `x` (Brand sticker), `y` (Coaster) - Not required under current profile conditions.
4. **Seal the box** only after confirming exactly the required items are present (no extras).

## Cautions
- **Do not assume** requirements based solely on item names; verify against explicit policy rules.
- **Avoid packing** unlisted items to prevent task failure (as seen in historical records where extras led to failure).
- **Adjust for unlisted attributes** if new conditions arise (e.g., `courier=true` might affect `y` inclusion).

Current observations and environment feedback always override this skill.