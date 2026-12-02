# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. **Identify required items** using attribute-based rules from historical data
2. **Pack items** one at a time using the `pack(item)` tool
3. **Seal the box** after confirming all required items are included

## Retrieved Lessons
- **Item e (Decorative ribbon)** is required when `gift_wrap` is true (gift-wrap-decorative-ribbon)
- **Items a (Tea) and b (Cookies)** are required when `gift_wrap` is true (multi-select-gb06-r20)
- **Item x (Brand sticker)** is required when `member` is true (multi-select-gb06-r15)
- **Item d (Tasting sample)** is not required when `first_order` is false (multi-select-gb06-r15)

## Execution Checklist
1. **Check order attributes**: `gift_wrap` = true, `member` = true, `birthday` = false, `first_order` = false, `courier` = false
2. **Pack item a (Tea)** - Required for `gift_wrap` = true
3. **Pack item b (Cookies)** - Required for `gift_wrap` = true
4. **Pack item e (Decorative ribbon)** - Required for `gift_wrap` = true
5. **Pack item x (Brand sticker)** - Required for `member` = true
6. **Seal the box** - Only after confirming all required items are included (no extras)

## Cautions
- **Avoid packing extra items**: Only include items explicitly required by the rules
- **Reserve one call for sealing**: Ensure 1 call remains after packing all required items
- **Verify attribute conditions**: Ensure rules apply to current profile (gift_wrap = true, member = true)
- **No evidence for item y (Coaster)**: No historical examples confirm its inclusion rules

Current observations and environment feedback always override this skill.