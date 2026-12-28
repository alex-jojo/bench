# Gift Packing with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a gift box when gift_wrap is true, birthday is false, and courier is false.

## Possible Strategies
- Evaluate items based on gift_wrap attribute and profile.
- Include items required by gift_wrap and member status.
- Exclude items not required by any attribute.

## Retrieved Lessons
- **multi-select-gb03-r11**: When first_order is false, gift_wrap is true, and courier is false, pack a, b, d, f.
- **multi-select-gb03-r17**: When member is false, pack x (Brand sticker).
- **multi-select-gb03-r02**: When courier is false, exclude items requiring courier status.

## Execution Checklist
1. **Pack a (Tea)**: Required when gift_wrap is true and first_order is false.
2. **Pack b (Cookies)**: Required when gift_wrap is true and first_order is false.
3. **Pack d (Tasting sample)**: Required when gift_wrap is true and courier is false (even though courier is false, this is per retrieved policy).
4. **Pack f (Extra cushioning pad)**: Required when gift_wrap is true and courier is false.
5. **Pack x (Brand sticker)**: Required when member is false.
6. **Seal** the box only when it contains exactly one unit of a, b, d, f, x and no others.

## Cautions
- Do not include birthday card (c) when birthday is false.
- Ensure only gift_wrap-related items (a, b, d, f) and member-related items (x) are packed.
- Verify that no extra items (e, y) are included.
- Current observations and environment feedback always override this skill.