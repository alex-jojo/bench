

## Packing Policy Rules

Evaluate each shelf item against the order attributes using these rules:

- **Birthday card (c)**: Required only if `birthday` is true.
- **Extra cushioning pad (f)**: Required if `courier` is true.
- **Brand sticker (x)**: Required if `gift_wrap` is true.
- **Coaster (y)**: Required if `first_order` is true and `member` is false.
- **Tasting sample (d)**: Never required.
- **Decorative ribbon (e)**: Required if both `gift_wrap` and `member` are true.
- **Tea (a)** and **Cookies (b)**: Always required unless explicitly excluded by the policy.

## General Packing Guidelines

1. **Attribute-based evaluation**: For each shelf item, determine if it is required based on the order's attributes (birthday, member, first_order, gift_wrap, courier). Items may be required by up to two attributes.

2. **No unneeded items**: Only pack items that are explicitly required by the order's attributes. Do not include items that are not required by any attribute.

3. **Check for exclusions**: If an item is only required under specific conditions (e.g., gift_wrap = true for decorative items), ensure those conditions are met before packing.

4. **Verify completeness**: Before sealing, confirm that the box contains exactly one unit of every required item and no extraneous items.

### Policy Alignment
These rules align with the store's fixed packing policy where items are required based on up to two attributes. The base items (a/b) are universally required, while conditional items (c/e/f) depend on specific order attributes as observed in all successful trajectories.
