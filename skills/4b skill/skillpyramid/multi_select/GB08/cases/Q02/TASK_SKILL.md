# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The packing decision is based on the order's attributes: birthday, first_order, member, gift_wrap, and courier.

## Possible Strategies
1. **Evaluate order attributes** to determine which shelf items are required.
2. **Pack** items according to the fixed policy:
   - **Tea (a)**: Required when `first_order` is true.
   - **Cookies (b)**: Required when `first_order` is true.
   - **Birthday card (c)**: Required when `birthday` is true.
   - **Tasting sample (d)**: Required when `courier` is true.
   - **Decorative ribbon (e)**: Required when `gift_wrap` is true.
   - **Extra cushioning pad (f)**: Required when `courier` is true.
   - **Brand sticker (x)**: Required when `member` is true.
   - **Coaster (y)**: Required when `courier` is true.
3. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-packing-policy**: Items are required based on specific order attributes rather than fixed item lists.
- **multi-select-gb08-r03**: First_order and member status influence the inclusion of Tea, Cookies, and Brand sticker.
- **multi-select-gb08-r14**: Birthday and first_order are primary drivers for including specific items.

## Execution Checklist
- **Check birthday status**: If true, include Birthday card (c).
- **Check first_order status**: If true, include Tea (a) and Cookies (b).
- **Check courier status**: If true, include Tasting sample (d) and Extra cushioning pad (f).
- **Check gift_wrap status**: If true, include Decorative ribbon (e).
- **Check member status**: If true, include Brand sticker (x).
- **Check courier status again**: If true, include Coaster (y).
- **Pack** each required item exactly once.
- **Seal** only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- **Policy may differ from intuitive expectations**: Verify against fixed rules rather than assumptions.
- **Unconfirmed items**: If an item's inclusion is uncertain (e.g., Decorative ribbon when gift_wrap is false), exclude it unless explicitly required by the policy.
- **Sealing is mandatory**: Only seal after confirming the box meets the exact requirements.
- **No extra items**: Avoid packing items not required by the order attributes.