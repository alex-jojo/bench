# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift wrapping based on order attributes (gift_wrap, member, courier) and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. **Identify required items** using order attributes:
   - **Item a (Tea)**: Required if `member` is true (confirmed by multi-select-gb06-r15)
   - **Item b (Cookies)**: Required if `member` is true (confirmed by multi-select-gb06-r15) and if `gift_wrap` is true (confirmed by multi-select-gb06-r20)
   - **Item e (Decorative ribbon)**: Required if `gift_wrap` is true (confirmed by gift-wrap-decorative-ribbon)
   - **Item x (Brand sticker)**: Required if `member` is true (confirmed by multi-select-gb06-r15)
2. **Pack exactly one unit** of each required item using `pack(item)` tool
3. **Seal the box** with `seal()` tool when all required items are packed

## Retrieved Lessons
- **gift-wrap-decorative-ribbon**: Item e (Decorative ribbon) is required when `gift_wrap` is true
- **multi-select-gb06-r15**: Items a (Tea), b (Cookies), and x (Brand sticker) are required when `member` is true
- **multi-select-gb06-r20**: Items a (Tea) and b (Cookies) are required when `gift_wrap` is true

## Execution Checklist
1. **Check order attributes**: Confirm `gift_wrap` = true, `member` = true, `courier` = true
2. **Pack item a (Tea)**: Required for `member` = true
3. **Pack item b (Cookies)**: Required for both `member` = true and `gift_wrap` = true
4. **Pack item e (Decorative ribbon)**: Required for `gift_wrap` = true (reuse gift-wrap-decorative-ribbon rule)
5. **Pack item x (Brand sticker)**: Required for `member` = true
6. **Seal the box**: Only after confirming exactly the required items (a, b, e, x) are included with no extras

## Cautions
- **Item y (Coaster)**: Uncertain requirement for `courier` = true; no confirmed rule in retrieved skills
- **Item f (Extra cushioning pad)**: No confirmed rule for `courier` = true; avoid unless explicitly required
- **Item c (Birthday card)**: Not required since `birthday` = false
- **Item d (Tasting sample)**: Not required since `first_order` = false
- **Task Success**: Ensure no extra items are packed and all required items are included exactly once

Current observations and environment feedback always override this skill.