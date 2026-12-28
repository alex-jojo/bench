# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: member, courier, gift_wrap. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. Evaluate shelf items against order attributes (member, courier, gift_wrap) to determine required items.
2. Pack one unit of each required item using `pack(item)` for shelf IDs.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- Member status (true) requires items a and b.
- Courier delivery (true) requires items d and f.
- Gift wrapping (true) requires items e and y.
- Member and courier combined require item x.

## Execution Checklist
- [ ] Pack item a (Tea) for member status.
- [ ] Pack item b (Cookies) for member status.
- [ ] Pack item d (Tasting sample) for courier delivery.
- [ ] Pack item f (Extra cushioning pad) for courier delivery.
- [ ] Pack item e (Decorative ribbon) for gift wrapping.
- [ ] Pack item y (Coaster) for gift wrapping.
- [ ] Pack item x (Brand sticker) for member and courier combination.
- [ ] Call `seal()` when all required items are packed.

## Cautions
- Only pack items explicitly required by attributes (member, courier, gift_wrap).
- Do not include items like c (Birthday card) when birthday is false.
- Ensure exactly one unit of each required item; no extra copies or missing items.
- Sealing is only allowed when the box contains exactly one unit of each required item.
- Adjust packing order as needed, but reserve the last call for sealing.