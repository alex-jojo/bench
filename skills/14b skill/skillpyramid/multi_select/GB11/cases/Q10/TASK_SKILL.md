# Conditional Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection and packing for gift boxes based on order attributes (birthday, member, courier)

## Possible Strategies
1. Evaluate each shelf item against the current order attributes (birthday=true, member=true, courier=true)
2. Pack exactly one unit of each item determined to be required by the fixed packing policy
3. Seal the box when all required items are packed with no extras

## Retrieved Lessons
- The fixed packing policy requires evaluating each item against up to two of the five order attributes (birthday, member, first_order, gift_wrap, courier)
- Items may be always required, never required, or conditionally required based on attribute combinations
- The agent must not assume item requirements based solely on attribute name matches

## Execution Checklist
1. **Check item a (Tea):** Required when `birthday` is true (confirmed in R17) and when `courier` is true (confirmed in R07). Current order has both attributes true → **Pack a**.
2. **Check item b (Cookies):** Required when `courier` is true (confirmed in R07) and when `member` is false (confirmed in R17). Current order has `courier`=true and `member`=true → **Pack b** based on courier rule.
3. **Check item c (Birthday card):** Required when `birthday` is true (confirmed in R17). Current order has `birthday`=true → **Pack c**.
4. **Check item f (Extra cushioning pad):** Required when `courier` is true (confirmed in R07). Current order has `courier`=true → **Pack f**.
5. **Exclude unneeded items:** 
   - **Item d (Tasting sample):** Not required (R17 shows 0 reward when packed).
   - **Item e (Decorative ribbon):** Only required when `gift_wrap`=true (not current case).
   - **Item x (Brand sticker):** Not required when `member`=true (R09 shows 0 reward when packed with `member`=false).
   - **Item y (Coaster):** Not required (R19 shows 0 reward when packed).

6. **Seal the box:** After packing `a`, `b`, `c`, and `f` exactly once, call `seal()`.

## Cautions
- Do not assume an item is required just because its name matches an attribute (e.g., "Birthday card" does not automatically mean it's required for `birthday`=true).
- Verify that each item's inclusion is based on the fixed packing policy, not assumptions.
- Ensure exactly one unit of each required item is packed (extra copies are penalized).
- Do not include items that are not required by the packing policy.

Current observations and environment feedback always override this skill.