

## Item Selection Rule
Always verify if an item is required by checking if it matches **at least one** of the order's attributes (birthday, member, first_order, gift_wrap, courier) or combinations of **up to two** attributes. Only pack items that meet this criterion.

## Required Items Logic
When gift_wrap is true, always include e (decorative ribbon) and f (extra cushioning pad). When birthday is true and gift_wrap is true, include c (birthday card). When first_order is true, include x (brand sticker).

## Sealing Condition
Only call seal after confirming the box contains exactly one unit of every required item and no other items.

When member is true, include item x (Brand sticker) as required.
