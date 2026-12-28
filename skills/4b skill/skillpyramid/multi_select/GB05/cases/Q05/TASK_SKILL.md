# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing with attribute-based selection. Pack exactly one unit of each required item based on order attributes, then seal the box.

## Possible Strategies
1. **Evaluate Attributes**: Check the truth values of order attributes (gift_wrap, birthday, member, first_order, courier).
2. **Pack Required Items**:
   - If `gift_wrap` is true, include `a (Tea)`, `b (Cookies)`, `d (Tasting sample)`, and `e (Decorative ribbon)`.
   - If `courier` is true, include `f (Extra cushioning pad)`.
   - If `birthday` is true, include `c (Birthday card)`.
   - If `member` is true, include `x (Brand sticker)`.
   - If `first_order` is true, include `y (Coaster)`.
3. **Seal Box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Gift wrap requires items like ribbon (e) and cushioning (f). Other attributes are false, so only gift_wrap is relevant.
- **multi-select-gb05-r05**: When gift_wrap is true, include a, b, d, e.
- **multi-select-gb05-r16**: When gift_wrap is true, e and f are required, but f is excluded here because courier is false.

## Execution Checklist
- **Check Attributes**: Confirm `gift_wrap` is true (it is).
- **Pack Items**:
  - `a (Tea)` – required for gift_wrap.
  - `b (Cookies)` – required for gift_wrap.
  - `d (Tasting sample)` – required for gift_wrap.
  - `e (Decorative ribbon)` – required for gift_wrap.
- **Avoid Extra Items**:
  - `c (Birthday card)` – not required (birthday is false).
  - `f (Extra cushioning pad)` – not required (courier is false).
  - `x (Brand sticker)` – unconfirmed requirement (member is false).
  - `y (Coaster)` – not required (first_order is false).
- **Seal Box**: Only after confirming exactly one unit of each required item.

## Cautions
- Do not assume items are required based on attribute names alone. Verify against fixed packing policy.
- Ensure no extra items are included beyond those dictated by attributes.
- Current observations and environment feedback always override this skill.