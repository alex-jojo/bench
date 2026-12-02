# Pack and Seal Gift Box for Courier Delivery with Birthday and Member Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs a gift box for courier delivery with birthday and member attributes, ensuring required items are included based on order attributes.

## Possible Strategies
1. Use courier delivery pattern to include a (Tea), b (Cookies), and f (Extra cushioning pad).
2. Add c (Birthday card) for birthday occasion.
3. Add x (Brand sticker) for member status.
4. Ensure exactly one unit of each required item and no extras.

## Retrieved Lessons
- **courier-delivery-gift-packing-pattern**: Base items a, b, f for courier delivery.
- **multi-select-gb08-r10**: Add c (Birthday card) when birthday is true.
- **pack-courier-items**: Pack a, b, f when courier is true.

## Execution Checklist
1. Confirm courier delivery is true (it is).
2. Pack `a` (Tea) using `pack('a')`.
3. Pack `b` (Cookies) using `pack('b')`.
4. Pack `f` (Extra cushioning pad) using `pack('f')`.
5. Since birthday is true, pack `c` (Birthday card) using `pack('c')`.
6. Since member is true, pack `x` (Brand sticker) using `pack('x')`.
7. Verify the box contains exactly one unit of `a`, `b`, `f`, `c`, and `x` with no extras.
8. Call `seal()` to finalize the box.

## Cautions
- Ensure items are only packed based on allowed attributes (up to two attributes per item).
- Verify no extra items (e.g., `e`, `d`, `y`) are added beyond required.
- Seal only when the box contains exactly one unit of each required item.
- Do not pack items not explicitly required by the policy.