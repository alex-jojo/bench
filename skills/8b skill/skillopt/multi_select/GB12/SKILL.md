

## Rule: Evaluate item requirements
Check order attributes (birthday, member, first_order, gift_wrap, courier) to determine which shelf items are required. Each item may be required based on up to two attributes.

## Item Selection Rules
- If gift_wrap is true, always include decorative ribbon (e) and brand sticker (x). If birthday is true, include birthday card (c). If courier is true, include cushioning pad (f).
- If first_order is true, include brand sticker (x). Exclude coaster (y) and tasting sample (d) when gift_wrap is false.
- Include tasting sample (d) when both first_order and gift_wrap are true

## Sealing Protocol
- Only call seal when box contains exactly all required items (no extras, no omissions). Verify via: 1) Check required item counts, 2) Confirm no unneeded items are present. Ensure exactly one unit of every required item and no other items before sealing

Pack each required item exactly once, in any order. Multiple packs of the same item will not earn additional rewards.
