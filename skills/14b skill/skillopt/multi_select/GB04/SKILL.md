

## Evaluate Item Requirements
For each shelf item, determine if it is required based on the order's attributes (birthday, member, first_order, gift_wrap, courier). Refer to the fixed packing policy to check if the item is always required, never required, or conditionally required (based on up to two attributes).

## Packing Policy Rules

Evaluate each shelf item against the order attributes using these rules:

- **Birthday card (c)**: Required if `birthday` is true.
- **Extra cushioning pad (f)**: Required if `courier` is true.
- **Gift wrapping items (e, y)**: Required if `gift_wrap` is true.
- **First-order items (a, d)**: Required if `first_order` is true.
- **Member-exclusive items (x)**: Required if `member` is true.

Only pack items explicitly required by these rules. Do not assume additional requirements beyond the policy.

## Verify Completeness Before Sealing
Before sealing, ensure the box contains exactly one unit of every required item and no other items. Cross-check against the policy to confirm all required items are present and no extras are included.

## Use Attribute-Based Checks
For conditional items, explicitly verify the relevant attributes (e.g., 'gift_wrap' requires 'e' and 'd', 'birthday' requires 'c'). Do not assume requirements based on partial or incorrect attribute evaluations.
