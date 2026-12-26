# Attribute-Based Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for orders with courier and gift wrap enabled. Packs exactly one unit of required items based on order attributes and seals the box when complete.

## Possible Strategies
1. Evaluate each shelf item against the five attributes (birthday, member, first_order, gift_wrap, courier) to determine inclusion.
2. Pack items required by the current profile: 
   - `gift_wrap` true → pack `d` (Tasting sample), `e` (Ribbon), `x` (Sticker)
   - `courier` true → pack `f` (Extra cushioning pad)
   - `first_order` false → exclude `a` (Tea), `b` (Cookies)
   - `birthday` false → exclude `c` (Birthday card)
   - `member` false → no additional requirements

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Use attribute combinations to determine required items.
- **multi-select-gb11-r12**: Courier true requires `f`, gift wrap true requires `e` and `x`.
- **multi-select-gb11-r08**: Gift wrap true requires `d` and `e`.

## Execution Checklist
1. Confirm `gift_wrap` is true → pack `d`, `e`, `x`.
2. Confirm `courier` is true → pack `f`.
3. Ensure no other items are packed (exclude `a`, `b`, `c`, `y` based on attribute values).
4. Call `seal()` only after confirming the box contains exactly one unit of each required item (`d`, `e`, `f`, `x`).

## Cautions
- Assumes fixed policy; exact item requirements depend on attribute combinations not explicitly defined in the task.
- Do not add unneeded items like `y` (Coaster) when `gift_wrap` is false.
- Verify that all required items are packed once and no extras are added before sealing.