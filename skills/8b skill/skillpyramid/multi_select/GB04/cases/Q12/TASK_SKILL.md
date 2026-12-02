# Gift Box Packing Rules for Courier and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Evaluate order attributes (courier=true, first_order=true) against conditional rules.
2. Identify required items based on policy rules:
   - **Item 'd' (Tasting sample)**: Required if `courier` is true (overrides gift_wrap condition)
   - **Item 'y' (Coaster)**: Required if `courier` is true
   - **Item 'x' (Brand sticker)**: Required if `first_order` is true
   - **Item 'f' (Extra cushioning pad)**: Required if `courier` is true
   - **Item 'a' (Tea)**: Required if `first_order` or `member` is true
   - **Item 'b' (Cookies)**: Required if `first_order` or `member` is true
3. Pack one unit of each required item
4. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **multi-select-gb04-r10**: Requires 'x' (Brand sticker) for first_order=true
- **multi-select-gb04-r11**: Adds 'd' (Tasting sample) and 'y' (Coaster) for courier=true
- **conditional-item-inclusion-based-on-attributes**: Evaluates 'a', 'b', 'f' based on first_order and courier

## Execution Checklist
1. **Check courier status**: Confirm `courier` is true
2. **Check first_order status**: Confirm `first_order` is true
3. **Pack 'd' (Tasting sample)**: Required for courier delivery
4. **Pack 'y' (Coaster)**: Required for courier delivery
5. **Pack 'x' (Brand sticker)**: Required for first_order
6. **Pack 'f' (Extra cushioning pad)**: Required for courier delivery
7. **Pack 'a' (Tea)**: Required for first_order (even if member is false)
8. **Pack 'b' (Cookies)**: Required for first_order (even if member is false)
9. **Seal the box**: Only after confirming all required items are included and no extras are present

## Cautions
- Avoid adding items not specified in the required list
- Ensure exactly one unit of each required item is packed
- Do not pack items like 'c' (Birthday card) or 'e' (Decorative ribbon) unless explicitly required by attributes
- Reserve one call to seal the box after all required items are packed

Current observations and environment feedback always override this skill.