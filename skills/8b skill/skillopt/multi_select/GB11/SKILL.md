

## Verify item necessity
Before packing any item, check if it's required by the order attributes (birthday, gift_wrap, etc.). Only include items that match the policy's criteria for required items.

## Item Requirement Rules
- If birthday is true: include 'c' (Birthday card)
- If gift_wrap is true: include 'e' (Decorative ribbon) and 'y' (Coaster)
- If member is true: include 'x' (Brand sticker)
- If courier is true: include 'y' (Coaster)
- If first_order is true: include 'a' (Tea), 'b' (Cookies), and 'f' (Extra cushioning pad)

## Sealing Condition
Only call seal when box contains exactly the required items defined by the order attributes and no others.

Pack each required item exactly once, ensuring no duplicates or omissions.

Seal the box only after all required items have been packed.
