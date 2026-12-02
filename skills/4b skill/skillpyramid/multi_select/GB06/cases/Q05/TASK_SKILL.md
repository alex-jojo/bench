# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a generalized workflow for mapping customer order attributes to item inclusion, enabling dynamic packing decisions based on attribute combinations.

## Possible Strategies
1. **Evaluate Order Attributes**: Check the values of `gift_wrap` and other relevant attributes.
2. **Apply Gift Wrap Logic**: If `gift_wrap` is true, include wrapping items (e.g., ribbon, sticker) and padding (e.g., cushioning pad).
3. **Exclude Unneeded Items**: Avoid including items not required by the current attribute combination.

## Retrieved Lessons
- **"gift-packing-based-on-order-attributes"**: Maps items to attributes (e.g., ribbon for gift_wrap).
- **"attribute-driven-gift-packing"**: Defines rules for gift_wrap requiring wrapping items and padding.
- **"multi-select-gb06-r13"**: Highlights that gift_wrap requires ribbon and padding even when first_order is false.

## Execution Checklist
1. **Check `gift_wrap`**: If true, proceed to pack wrapping items and padding.
2. **Pack `e` (Decorative ribbon)**: Required by `gift_wrap` (true).
3. **Pack `f` (Extra cushioning pad)**: Required by gift_wrap policy, regardless of courier status.
4. **Verify Box Contents**: Ensure box contains exactly one unit of `e` and `f`.
5. **Seal Box**: Only after confirming no extra items and correct quantities.

## Cautions
- Assumes gift_wrap requires wrapping items (e.g., ribbon) and padding (e.g., cushioning pad).
- If store policy changes, adjust rules for wrapping items or padding.
- Do not include items like `x` (brand sticker) if member status is false.
- Always verify box contents before sealing to avoid penalties.