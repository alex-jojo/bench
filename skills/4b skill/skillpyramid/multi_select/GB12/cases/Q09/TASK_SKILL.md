# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven item packing for orders with birthday, courier, first_order, gift_wrap, and member attributes set to true.

## Possible Strategies
1. Identify required items using profile attributes:
   - Birthday (true) → pack c (Birthday card)
   - Courier (true) → pack d (Tasting sample), f (Extra cushioning pad)
   - First_order (true) → pack a (Tea), b (Cookies)
   - Gift_wrap (true) → pack e (Decorative ribbon)
   - Member (true) → no explicit requirement for x (Brand sticker)
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **c (Birthday card)** is always required when `birthday` is true (multi-select-gb12-r17).
- **e (Decorative ribbon)** is required when `gift_wrap` is true (multi-select-gb12-r17, r15).
- **a (Tea)** and **b (Cookies)** are required when `first_order` is true (multi-select-gb12-r02, r03).
- **d (Tasting sample)** and **f (Extra cushioning pad)** are required when `courier` is true (multi-select-gb12-r03, r15).
- **x (Brand sticker)** is never required in this profile (multi-select-gb12-r17, r02).

## Execution Checklist
1. Confirm `birthday` is true → pack c.
2. Confirm `courier` is true → pack d, f.
3. Confirm `first_order` is true → pack a, b.
4. Confirm `gift_wrap` is true → pack e.
5. Pack one unit of each identified item (a, b, c, d, e, f).
6. Seal the box only when the box contains exactly one unit of each required item and no others.

## Cautions
- Do not assume items are required beyond explicit attribute correlations.
- Verify each item's requirement against the fixed packing policy.
- Avoid packing unneeded items like x (Brand sticker) or y (Coaster) unless explicitly required.
- Sealing is only allowed when the box meets the exact item count criteria.
- Items cannot be removed once packed.