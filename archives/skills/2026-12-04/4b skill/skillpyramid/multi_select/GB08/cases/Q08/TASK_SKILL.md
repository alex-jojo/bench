# Courier Gift Wrap Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box for a courier delivery order with gift wrap and first-order attributes, ensuring exactly one unit of each required item.

## Possible Strategies
1. Use courier delivery base items (a: Tea, b: Cookies, f: Extra cushioning pad) when courier is true.
2. Add decorative ribbon (e: Decorative ribbon) for gift wrap.
3. Confirm first-order requirements do not add additional items beyond courier base items.
4. Avoid including unneeded items (c: Birthday card, d: Tasting sample, x: Brand sticker, y: Coaster) unless explicitly required by attributes.

## Retrieved Lessons
- **courier-delivery-gift-packing-pattern**: Integrates courier delivery and gift wrap requirements, adding e (Decorative ribbon) for gift_wrap.
- **multi-select-gb08-r11**: Specifies courier base items (a, b, f) when delivery is true.
- **multi-select-gb08-r10**: Adds e (Decorative ribbon) for gift_wrap, aligning with gift_wrap=true.

## Execution Checklist
1. Pack `a` (Tea) - required for courier delivery.
2. Pack `b` (Cookies) - required for courier delivery.
3. Pack `f` (Extra cushioning pad) - required for courier delivery.
4. Pack `e` (Decorative ribbon) - required for gift_wrap.
5. Verify box contains exactly one unit of `a`, `b`, `f`, and `e`.
6. Call `seal()` only when the box meets the criteria.

## Cautions
- Do not add `c` (Birthday card) as birthday is false.
- Avoid including `d` (Tasting sample), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by attributes.
- Ensure no extra copies of required items are added.
- Current observations and environment feedback always override this skill.