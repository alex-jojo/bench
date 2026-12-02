

When determining required items, cross-check each shelf item against the order attributes (birthday, member, first_order, gift_wrap, courier) using the fixed policy. Only include items explicitly required by the policy for the current attribute combination.

If gift_wrap is true, include e (Decorative ribbon) and c (Birthday card) if birthday is true. If first_order is true, include d (Tasting sample). If member is true, include x (Brand sticker). Only pack items explicitly required by at most two attributes; exclude all others.

## Seal only when complete
Call seal() only after the box contains exactly one unit of every required item and no other items. Reserve one tool call to seal the box after confirming all required items are packed.

Before sealing, verify that the box contains exactly one unit of every required item and no additional items. Use the policy to confirm completeness.
