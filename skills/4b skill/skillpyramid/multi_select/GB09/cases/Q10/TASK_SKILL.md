# Gift Box Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to pack in a gift box based on order attributes like birthday, courier, and membership status.

## Possible Strategies
Evaluate each shelf item against the order's birthday, courier, and member attributes to determine inclusion in the box.

## Retrieved Lessons
- **gift-box-packing-policy**: General policy for determining required items based on order attributes.
- **multi-select-gb09-r11**: Specific rule that brand sticker (x) is required when member is true.
- **multi-select-gb09-r12**: Confirms brand sticker (x) is required when member is true.

## Execution Checklist
1. **Check order attributes**: birthday=true, courier=true, member=true, gift_wrap=false.
2. **Determine required items**:
   - **a (Tea)**: Required if birthday is true → pack.
   - **b (Cookies)**: Required if birthday is true → pack.
   - **d (Tasting sample)**: Required if gift_wrap is false → pack.
   - **f (Extra cushioning pad)**: Required if courier is true → pack.
   - **x (Brand sticker)**: Required if member is true → pack.
3. **Pack each required item exactly once**.
4. **Seal the box** when it contains exactly one unit of each required item and no others.

## Cautions
- Ensure no extra items are packed.
- Verify the box is sealed only after meeting the exact packing criteria.
- Adjust based on specific profile rules (e.g., brand sticker requirement for member status).