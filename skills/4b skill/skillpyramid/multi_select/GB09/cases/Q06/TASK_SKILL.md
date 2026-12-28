# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a gift box when the customer is a member and gift wrapping is requested.

## Possible Strategies
Use order attributes (member: true, gift_wrap: true) to determine required items. Member status requires brand sticker, gift wrap requires ribbon and cushioning.

## Retrieved Lessons
- **gift-box-packing-policy**: Required items are determined by order attributes. Member status affects brand sticker, gift wrap affects ribbon and cushioning.
- **multi-select-gb09-r11**: Brand sticker is required when member is true.
- **multi-select-gb09-r12**: Gift wrap requires decorative ribbon and coaster.

## Execution Checklist
1. **Check order attributes**: member is true, gift_wrap is true, birthday is false, courier is false, first_order is false.
2. **Pack required items**:
   - **b (Cookies)**: Required because gift_wrap is true.
   - **c (Birthday card)**: Required because gift_wrap is true.
   - **e (Decorative ribbon)**: Required because gift_wrap is true.
   - **y (Coaster)**: Required because gift_wrap is true.
3. **Seal the box** only after confirming exactly one unit of each required item and no others.

## Cautions
- Ensure no extra items are packed. Verify attributes match the current order.
- The brand sticker (x) is not required here because member is true, and the policy states it is only required when member is false.
- The tasting sample (d) and cushioning pad (f) are not required because gift_wrap is true but courier is false.