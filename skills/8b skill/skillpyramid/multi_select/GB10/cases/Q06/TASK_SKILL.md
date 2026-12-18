# Gift Wrap Member Box Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and pack the required items for a gift box when gift wrapping is requested (`gift_wrap: true`) and the customer is a store member (`member: true`).

## Possible Strategies
1. **Verify** `gift_wrap` is true and `member` is true.
2. **Pack** the core gift wrapping items: Tea (`a`), Cookies (`b`), and Extra cushioning pad (`f`).
3. **Seal** the box after confirming exactly these three items are included.

## Retrieved Lessons
- **pack-a-b-f-for-gift-wrap**: Gift wrapping requires Tea (`a`), Cookies (`b`), and Extra cushioning pad (`f`) when `gift_wrap` is true.
- **multi-select-gb10-r17**: Member status does not add additional requirements beyond gift wrapping items when `birthday` is false.

## Execution Checklist
- **Check** `gift_wrap` is true and `member` is true.
- **Pack** `a` (Tea) if `gift_wrap` is true.
- **Pack** `b` (Cookies) if `gift_wrap` is true.
- **Pack** `f` (Extra cushioning pad) if `gift_wrap` is true.
- **Seal** the box only after confirming exactly `a`, `b`, and `f` are present with no extras.

## Cautions
- **Avoid** adding items like `c` (Birthday card) or `e` (Decorative ribbon) unless `birthday` is true.
- **Do not** include `x` (Brand sticker) or `y` (Coaster) as they are not required for this profile.
- **Reserve** one call to seal the box after packing all required items.

Current observations and environment feedback always override this skill.