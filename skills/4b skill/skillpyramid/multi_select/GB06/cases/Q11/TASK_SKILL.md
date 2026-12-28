# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items according to specific order attributes when their conditions are met.

## Possible Strategies
1. **Evaluate each shelf item against the order attributes** (member, gift_wrap, courier, birthday, first_order).
2. **Pack items that match up to two attributes** (e.g., member and courier).
3. **Ensure exactly one unit of each required item** and no extras before sealing.

## Retrieved Lessons
- **attribute-driven-packing**: Packs items based on order attributes when their conditions are met.
- **multi-select-gb06-r04**: x (Brand sticker) is required when courier is true; f (Extra cushioning pad) is never required.
- **multi-select-gb06-r05**: a (Tea) and b (Cookies) are required if first_order is true, but this is false here.
- **multi-select-gb06-r19**: a (Tea) and b (Cookies) are required when member is true.

## Execution Checklist
1. **Check order attributes**: member is true, courier is true, gift_wrap is true, birthday is false, first_order is false.
2. **Pack items based on attributes**:
   - **Member**: pack a (Tea), b (Cookies), f (Extra cushioning pad), x (Brand sticker).
   - **Courier**: pack f (Extra cushioning pad), x (Brand sticker), y (Coaster).
   - **Gift_wrap**: pack e (Decorative ribbon), y (Coaster), f (Extra cushioning pad).
3. **Combine required items**: a, b, e, f, x, y (no duplicates).
4. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Cautions
- **Avoid packing unneeded items**: e.g., c (Birthday card) is not required since birthday is false.
- **Ensure no extra items**: only pack items that match up to two attributes.
- **Sealing is conditional**: only allowed when the box contains exactly the required items.
- **Current profile**: member and courier are true, so a, b, f, x are required. Gift_wrap is true, so e and y are required. F is packed in both courier and member conditions.