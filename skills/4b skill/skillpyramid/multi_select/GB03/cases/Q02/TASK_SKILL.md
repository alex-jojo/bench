# Gift Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on birthday and first_order attributes, and seal the box when conditions are met.

## Possible Strategies
- Check if birthday is true (pack birthday card).
- Check if first_order is true (pack cookies if gift_wrap is false).
- Check if birthday is true (pack decorative ribbon).
- Check if member is false (pack brand sticker).
- Seal the box only when it contains exactly one unit of each required item.

## Retrieved Lessons
- **pack-birthday-card-on-birthday**: Pack the birthday card (c) when birthday is true.
- **multi-select-gb03-r17**: Pack cookies (b) when gift_wrap is false, decorative ribbon (e) when birthday is true, and brand sticker (x) when member is false.

## Execution Checklist
1. **Pack** item `b` (Cookies) if `gift_wrap` is false (which it is).
2. **Pack** item `c` (Birthday card) if `birthday` is true (which it is).
3. **Pack** item `e` (Decorative ribbon) if `birthday` is true (which it is).
4. **Pack** item `x` (Brand sticker) if `member` is false (which it is).
5. **Seal** the box only when it contains exactly one unit of each required item (b, c, e, x) and no others.

## Cautions
- Ensure no extra items are packed beyond the required ones.
- Verify that attributes match policy requirements (e.g., courier is false, so tasting sample and cushioning pad are not required).
- Current observations and environment feedback always override this skill.