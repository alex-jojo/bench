

## Item Selection Policy
When evaluating items:
1. Check if the item is required by at least one attribute (birthday, member, first_order, gift_wrap, courier)
2. Only pack items explicitly mandated by the policy for the current order attributes
3. Avoid adding items not specified in the required item list for these attributes

Pack each required item exactly once, in any order. Do not add extra units or include unneeded items.

Seal the box only when the box contains exactly one unit of every required item and no other items.

If gift_wrap is true, include items c (Birthday card) and e (Decorative ribbon).
