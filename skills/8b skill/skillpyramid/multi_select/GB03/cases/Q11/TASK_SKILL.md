# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Analyze order attributes (gift_wrap, member, courier) to identify required items
2. Use historical patterns to verify conditional inclusion rules
3. Pack one unit of each required item
4. Seal the box with exactly the required items

## Retrieved Lessons
- **Item a (Tea)**: Required when `gift_wrap` is true or `member` is true
- **Item b (Cookies)**: Required when `gift_wrap` is true or `first_order` is false
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true
- **Item f (Extra cushioning pad)**: Required when `courier` is true
- **Item c (Birthday card)**: Only required if `birthday` is true (not applicable here)
- **Items x (Brand sticker) and y (Coaster)**: No clear inclusion rules in this profile

## Execution Checklist
1. **Verify attributes**: `gift_wrap` (true), `courier` (true), `member` (true), `first_order` (false), `birthday` (false)
2. **Pack required items**:
   - Pack `a` (Tea) - required by `gift_wrap` and `member`
   - Pack `b` (Cookies) - required by `gift_wrap` and `first_order` being false
   - Pack `e` (Decorative ribbon) - required by `gift_wrap`
   - Pack `f` (Extra cushioning pad) - required by `courier`
3. **Confirm no extras**: Ensure only `a`, `b`, `e`, and `f` are in the box
4. **Seal the box** when containing exactly these items

## Cautions
- Avoid packing `c` (Birthday card) since `birthday` is false
- Do not include `x` (Brand sticker) or `y` (Coaster) without explicit attribute triggers
- Reserve one call to seal the box after confirming all required items are included
- If any attribute conditions change, re-evaluate required items

Current observations and environment feedback always override this skill.