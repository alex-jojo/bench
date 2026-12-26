# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing to determine required items based on customer order attributes (birthday, first_order, member) and profile-specific rules.

## Possible Strategies
1. **Evaluate Order Attributes**: Check the values of first_order, birthday, courier, gift_wrap, and member.
2. **Pack Items Based on Conditions**:
   - **a (Tea)**: Required if `first_order` or `member` is true.
   - **b (Cookies)**: Required if `first_order` is true.
   - **c (Birthday card)**: Required if `birthday` is true.
   - **d (Tasting sample)**: Required if `first_order` is true (per profile-specific rules).
   - **x (Brand sticker)**: Required if `member` is true.
3. **Seal the Box**: Only seal when the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute-driven logic**: Map `first_order`, `birthday`, and `member` to required items (a, b, c, d, x).
- **Profile-specific rules**: First_order and member status trigger inclusion of a, b, d, x; birthday triggers c.
- **Fixed policy**: Ensure no extra items are added beyond required by attributes.

## Execution Checklist
- **Check Attributes**: Confirm `first_order: true`, `birthday: true`, `member: true`.
- **Pack Required Items**:
  - **a (Tea)**: Required by `first_order` or `member`.
  - **b (Cookies)**: Required by `first_order`.
  - **c (Birthday card)**: Required by `birthday`.
  - **d (Tasting sample)**: Required by `first_order` (profile-specific rule).
  - **x (Brand sticker)**: Required by `member`.
- **Verify Box**: Ensure exactly one unit of each required item (a, b, c, d, x) and no extras.
- **Seal Box**: Call `seal()` only when the box meets criteria.

## Cautions
- Avoid adding unneeded items (e.g., e, f, y) or extra copies.
- Profile-specific rules may override general attribute mappings.
- If `gift_wrap` or `courier` are true, they do not affect this profile’s required items.
- Always verify the box contains exactly one unit of each required item before sealing.