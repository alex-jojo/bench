# Gift Box Packing Conditional Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, first_order, gift_wrap, courier) using conditional item inclusion rules.

## Possible Strategies
1. Evaluate each shelf item against the order attributes using these rules:
   - **Item c (Birthday card)**: Required if `birthday` is true
   - **Item e (Decorative ribbon)**: Required if `gift_wrap` is true
   - **Item f (Extra cushioning pad)**: Required if `courier` is true
   - **Item a (Tea) and b (Cookies)**: Required if `member` or `first_order` is true
   - **Items d, x, y**: Never required in this profile

2. Pack one unit of each required item using `pack(item)` calls
3. Reserve the final call to execute `seal()`

## Retrieved Lessons
- Birthday card (c) is confirmed required for birthday orders
- Decorative ribbon (e) is required for gift wrapping
- Extra cushioning pad (f) is required for courier delivery
- Tea (a) and Cookies (b) are required for members or first-time orders
- Tasting sample (d), Brand sticker (x), and Coaster (y) are never required

## Execution Checklist
- [ ] Verify `birthday` = true → pack item c
- [ ] Verify `gift_wrap` = true → pack item e
- [ ] Verify `courier` = true → pack item f
- [ ] Verify `member`/`first_order` = true → pack items a and b
- [ ] Confirm box contains exactly: [c, e, f, a, b]
- [ ] Call `seal()` as the final action

## Cautions
- Avoid adding items d, x, or y unless explicitly required by other attributes
- Ensure no item is packed based on more than two attributes
- Verify all required items are included based on current profile
- Reserve one call for sealing to meet completion criteria

Current observations and environment feedback always override this skill.