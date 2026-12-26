

## Item Selection Rules
- If gift_wrap is true, include e (Decorative ribbon) and x (Brand sticker)
- If birthday is true, include c (Birthday card)
- If first_order is true, include a (Tea) and b (Cookies)
- Never include y (Coaster) unless birthday is true
- Always verify all required items are present before sealing

## Sealing Verification
Only call seal when:
1. Box contains exactly one unit of every required item
2. No extra items are present
3. Calls_left > 0
4. All required items from the policy are included

## Attribute Enforcement
When packing, evaluate order attributes (birthday, member, first_order, gift_wrap, courier) and pack only items explicitly required by the fixed policy. Never add unlisted items.

When first_order is true, include 'd' (Tasting sample).
