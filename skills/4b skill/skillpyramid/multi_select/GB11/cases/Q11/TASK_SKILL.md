# Attribute-Based Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for orders with courier, gift wrap, and member status. Ensures exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Evaluate each shelf item against the five attributes (birthday, member, first_order, gift_wrap, courier) to determine if it is required per the fixed policy.
2. Pack required items one unit each, ensuring no duplicates or unneeded items.
3. Seal the box only when all required items are present once.

## Retrieved Lessons
- **attribute-driven-gift-packing-pattern**: Uses attributes to determine requirements (e.g., member + courier → a, b, d, f, x; gift_wrap → e, x).
- **multi-select-gb11-r12**: Includes f (courier true), e (gift_wrap true), x (member + courier true).
- **multi-select-gb11-r08**: Includes d (gift_wrap true), e (gift_wrap true).

## Execution Checklist
1. **Check attributes**: 
   - `member: true`, `courier: true`, `gift_wrap: true`, `first_order: false`, `birthday: false`.
2. **Pack required items**:
   - `a` (Tea): Required by member + courier.
   - `b` (Cookies): Required by member + courier.
   - `d` (Tasting sample): Required by gift_wrap.
   - `e` (Decorative ribbon): Required by gift_wrap.
   - `f` (Extra cushioning pad): Required by courier.
   - `x` (Brand sticker): Required by member + courier.
3. **Seal** the box after confirming exactly one unit of each required item.

## Cautions
- Policy is fixed; items are required based on up to two attributes.
- Courier and gift wrap may require specific items (e.g., ribbon, cushioning).
- Member status may influence brand stickers.
- No item removal once packed; sealing must occur exactly when all required items are present.
- Unneeded items (e.g., `c`, `y`) must not be included.