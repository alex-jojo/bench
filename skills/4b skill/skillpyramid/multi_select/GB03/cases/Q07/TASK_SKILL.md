# Gift Packing for Birthday with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a birthday order with gift wrap, including required items based on order attributes.

## Possible Strategies
Evaluate each shelf item against the order's birthday, gift_wrap, and member attributes to determine required items. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **multi-select-gb03-r13**: Pack a, b, d, e, and c when birthday and gift_wrap are true.
- **multi-select-gb03-r18**: Pack a (if first_order and member are true), b (if member is true), d (if courier is true), e (if gift_wrap or birthday is true), f (if courier or gift_wrap is true), x (if member or first_order is true).
- **multi-select-gb03-r17**: Pack c (birthday card) when birthday is true, e (decorative ribbon) when birthday is true, and f (extra cushioning pad) when courier is true.

## Execution Checklist
1. **Pack a (Tea)**: Required when gift_wrap is true.
2. **Pack b (Cookies)**: Required when gift_wrap is true and member is true.
3. **Pack c (Birthday card)**: Required when birthday is true.
4. **Pack e (Decorative ribbon)**: Required when gift_wrap is true or birthday is true.
5. **Pack f (Extra cushioning pad)**: Required when gift_wrap is true.
6. **Pack x (Brand sticker)**: Required when member is true.
7. **Seal** the box only when it contains exactly one unit of each required item (a, b, c, e, f, x) and no others.

## Cautions
- Ensure no extra items (d, y) are packed.
- Verify that each required item is included once.
- Do not assume member status affects packing unless explicitly stated.
- Current observations and environment feedback always override this skill.