# Gift Box Packing for Birthday, Courier, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order with courier delivery, first purchase, and gift wrap. The box must contain only the required items, no extras, and be sealed once complete.

## Possible Strategies
1. Identify required items based on order attributes: birthday, courier, first_order, gift_wrap, and member.
2. Pack each required item once using the `pack(item)` tool.
3. Seal the box once all required items are packed and no extras are present.

## Retrieved Lessons
- **multi-select-gb10-r18**: First_order true requires Cookies (b), Tasting sample (d), Ribbon (e), Cushioning (f), Brand sticker (x), and Coaster (y).
- **multi-select-gb10-r10**: First_order and gift_wrap true require Tea (a), Cookies (b), and Cushioning (f).
- **multi-select-gb10-r03**: Birthday and gift_wrap true require Birthday card (c), Tea (a), Cookies (b), and Cushioning (f).
- **multi-select-gb10-r14**: First_order true requires Cookies (b), Tasting sample (d), and Ribbon (e) when gift_wrap is true.

## Execution Checklist
1. **Check attributes**: birthday = true, courier = true, first_order = true, gift_wrap = true, member = true.
2. **Pack required items**:
   - **a (Tea)**: Required by first_order and gift_wrap.
   - **b (Cookies)**: Required by first_order and gift_wrap.
   - **c (Birthday card)**: Required by birthday.
   - **d (Tasting sample)**: Required by first_order.
   - **e (Decorative ribbon)**: Required by gift_wrap.
   - **f (Extra cushioning pad)**: Required by gift_wrap and first_order.
   - **x (Brand sticker)**: Required by member.
   - **y (Coaster)**: Required by courier.
3. **Seal the box** after confirming exactly one unit of each required item is present and no extras.

## Cautions
- Attribute combinations may vary; verify item requirements against all applicable attributes.
- Ensure no extra items are packed, as this will result in a failed task.
- The policy allows up to two attributes to determine item inclusion, so cross-check all relevant attributes.