

## Required Items
- Pack 'a' (Tea) always.
- Pack 'b' (Cookies) always.
- Pack 'f' (Extra cushioning pad) always.

## Conditional Items
- Pack 'c' (Birthday card) if birthday is true.
- Pack 'd' (Tasting sample) if gift_wrap is false or (member is true and first_order is true).
- Pack 'e' (Decorative ribbon) if (member is true and first_order is true) or (gift_wrap is true and birthday is true).
- Pack 'y' (Coaster) if member is true or first_order is true.

Prohibited Items:
- No other items may be packed

State transitions:
- Sealing only allowed when box contains exactly one unit of every required item and no other items

Dependencies:
- pack(item) requires item to be in required list based on order attributes
- seal() requires box to match required items exactly
