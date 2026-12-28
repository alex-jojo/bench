# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box when no attributes are true.

## Possible Strategies
- Evaluate each shelf item against the five order attributes (birthday, gift_wrap, member, first_order, courier).
- Since all attributes are false, no items are required.
- Follow the fixed packing policy: only include items explicitly required by true attributes.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Confirms no items are required when all attributes are false.
- **multi-select-gb05-r05**: Explicitly states that items like `c` (Birthday card) are only required when `birthday` is true, which is false here.
- **multi-select-gb05-r16**: Notes that items like `e` (Ribbon) and `x` (Sticker) are only required when specific attributes are true, which are false here.

## Execution Checklist
1. **Check Attributes**: Confirm all order attributes (birthday, gift_wrap, member, first_order, courier) are false.
2. **Evaluate Item Dependencies**:
   - `a` (Tea): Required only if `gift_wrap` is true → false.
   - `b` (Cookies): Required only if `gift_wrap` is true → false.
   - `c` (Birthday card): Required only if `birthday` is true → false.
   - `d` (Tasting sample): Required only if `gift_wrap` is true → false.
   - `e` (Decorative ribbon): Required only if `gift_wrap` is true → false.
   - `f` (Extra cushioning pad): Required only if `courier` is true → false.
   - `x` (Brand sticker): Required only if `member` is true → false.
   - `y` (Coaster): Required only if `first_order` is true → false.
3. **Pack Items**: No items are required, so the box remains empty.
4. **Seal Box**: Call `seal()` when the box contains exactly one unit of each required item (none in this case).

## Cautions
- **Attribute-First Logic**: Packing decisions are strictly based on attribute values, not names.
- **Exact Matching**: The box must be empty (no items) to meet the "exactly one unit of each required item" criterion when no items are required.
- **No Overriding Rules**: Do not include items not explicitly required by true attributes.
- **Sealing Condition**: Only seal when the box is empty, as no items are required.