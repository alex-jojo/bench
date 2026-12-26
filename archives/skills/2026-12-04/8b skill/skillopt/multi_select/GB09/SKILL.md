

## Item Selection Rules
When gift_wrap is true, always include 'y' (Coaster) and 'e' (Decorative ribbon).
When member is true, include 'x' (Brand sticker).
When first_order is true, include 'b' (Cookies) and 'a' (Tea).
When courier is true, include 'f' (Extra cushioning pad).
Never add items not specified by these rules.

If birthday is true, include item c (Birthday card).

### Core Packing Protocol
1. Identify required items using order attributes (birthday, member, first_order, gift_wrap, courier).
2. Pack each required item exactly once - no extras, no omissions.
3. Seal only when the box contains precisely one unit of every required item and no other items.
