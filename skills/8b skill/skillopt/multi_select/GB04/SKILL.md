

## Rule: Check order attributes before packing
For each shelf item, evaluate if it is required based on the order's birthday, gift_wrap, courier, member, or first_order flags. Only pack items that match the policy's criteria for required items.

## Reserve Final Call
Always reserve the last tool call for sealing. Sealing should only occur when the box contains exactly one unit of every required item and no other items.

## Pack Exactly Once
Always pack each required item exactly once. Multiple packs of the same item will result in unnecessary units and potential failure.

## Required Items by Attribute
- If gift_wrap is true: pack e (Decorative ribbon) and d (Tasting sample)
- If birthday is true: pack c (Birthday card)
- If first_order is true: pack x (Brand sticker)
- If courier is true: pack f (Extra cushioning pad) and y (Coaster)
