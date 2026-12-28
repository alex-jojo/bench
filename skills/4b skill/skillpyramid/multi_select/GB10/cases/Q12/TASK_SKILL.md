# Gift Box Packing for Courier Delivery with First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a courier delivery with first_order attributes and seal the box.

## Possible Strategies
1. Identify required items based on courier delivery and first_order attributes.
2. Pack one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item.

## Retrieved Lessons
- **multi-select-gb10-r12**: For courier delivery with no birthday, items a (Tea), b (Cookies), and f (Extra cushioning pad) are required.
- **multi-select-gb10-r20**: For first_order with no gift wrap, items a (Tea), b (Cookies), and f (Extra cushioning pad) are required.
- **multi-select-gb10-r18**: For first_order, items b (Cookies) and d (Tasting sample) are required if gift_wrap is false.

## Execution Checklist
1. **Check attributes**: Courier is true, first_order is true, birthday is false, member is false, gift_wrap is false.
2. **Pack items**:
   - a (Tea): Required for courier delivery.
   - b (Cookies): Required for both courier and first_order.
   - d (Tasting sample): Required for first_order.
   - f (Extra cushioning pad): Required for courier and first_order.
3. **Seal the box** after confirming exactly one unit of each required item (a, b, d, f) is present.

## Cautions
- Assumes courier and first_order attributes are the primary factors.
- If `gift_wrap` is true, items e (Decorative ribbon) and f (Extra cushioning pad) may be required, but in this case, `gift_wrap` is false.
- Always verify the final box contains exactly one unit of each required item and no extras.