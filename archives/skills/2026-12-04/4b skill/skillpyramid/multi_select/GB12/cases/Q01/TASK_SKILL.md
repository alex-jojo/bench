# Gift Box Packing Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box according to order attributes, ensuring exactly one unit of each required item and no extras. Handles empty profiles when no attributes are true.

## Possible Strategies
1. Evaluate each shelf item against order attributes (birthday, gift_wrap, member, first_order, courier).
2. Pack items required by up to two attributes.
3. Seal the box only when it contains exactly one unit of each required item and no others.
4. If no attributes are true, seal an empty box.

## Retrieved Lessons
- **gift-box-packing-policy-framework**: Confirms policy applies to items required by up to two attributes.
- **gift-box-packing-policy**: Emphasizes sealing only when exactly one unit of each required item is present.
- **multi-select-gb12-r19**: Shows that items are not required when member is false and birthday is false.

## Execution Checklist
1. Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false.
2. Determine required items:
   - **e (Decorative ribbon)**: Not required (gift_wrap=false).
   - **x (Brand sticker)**: Not required (courier=false).
   - **f (Extra cushioning pad)**: Not required (first_order=false).
   - **a (Tea), b (Cookies)**: Not required (member=false).
   - **c (Birthday card)**: Not required (birthday=false).
   - **d (Tasting sample)**: Not required (courier=false).
   - **y (Coaster)**: Never required.
3. Confirm no items are required.
4. Call `seal()` to finalize the empty box.

## Cautions
- If no attributes are true, the box must be sealed empty.
- Never pack items not required by any attribute combination.
- Ensure sealing occurs only after exactly one unit of each required item is present.
- Do not add extra items beyond required ones.
- Policy applies to all order profiles, including empty ones.