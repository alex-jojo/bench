# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift packing for courier delivery with gift wrap, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Attribute Evaluation**: Check `first_order`, `gift_wrap`, and `courier` attributes.
2. **Item Selection**: Pack items based on attribute combinations:
   - `first_order` = true → pack `a` (Tea), `b` (Cookies), `d` (Tasting sample)
   - `gift_wrap` = true → pack `e` (Decorative ribbon)
   - `courier` = true → pack `f` (Extra cushioning pad)
3. **Sealing**: Call `seal()` only after confirming the box contains exactly one unit of each required item.

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Use attributes to determine required items and seal after exact packing.
- **multi-select-gb11-r08**: `first_order` and `gift_wrap` require `a`, `b`, `d`, `e`.
- **multi-select-gb11-r12**: `courier` requires `f` (Extra cushioning pad).

## Execution Checklist
1. Pack `a` (Tea) if `first_order` is true.
2. Pack `b` (Cookies) if `first_order` is true.
3. Pack `d` (Tasting sample) if `first_order` is true or `courier` is true.
4. Pack `e` (Decorative ribbon) if `gift_wrap` is true.
5. Pack `f` (Extra cushioning pad) if `courier` is true.
6. Seal the box only when it contains exactly one unit of each required item (a, b, d, e, f) and no extras.

## Cautions
- Avoid packing unneeded items like `c` (Birthday card) when `birthday` is false.
- Ensure `x` (Brand sticker) and `y` (Coaster) are not included unless explicitly required by attributes.
- Do not pack multiple units of any item.
- Confirm sealing occurs only after all required items are packed once.