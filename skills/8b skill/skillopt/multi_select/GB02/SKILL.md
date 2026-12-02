

## Item Selection Rules
- If `gift_wrap` is true, pack e (Decorative ribbon) and x (Brand sticker) if `birthday` is true
- If `birthday` is true, pack c (Birthday card)
- If `first_order` is true, pack a (Tea) and b (Cookies)
- If `courier` is true, pack f (Extra cushioning pad)
- Always exclude y (Coaster) unless explicitly required by policy
- Exclude d (Tasting sample) unless `first_order` is true

## Sealing Protocol
1. Verify box contains exactly one unit of every required item
2. Confirm no unneeded items are present
3. Only call `seal()` when both conditions are met

Reserve the final tool call for sealing after all required items have been packed. Only execute seal when the box contains exactly one unit of every required item and no other items.

Pack each required item exactly once before sealing to ensure correct quantity and completeness.
