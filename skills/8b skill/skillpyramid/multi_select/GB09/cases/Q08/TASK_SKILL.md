# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for a gift box based on order attributes (birthday, gift_wrap, first_order, courier, member) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Analyze order attributes to identify required items from the shelf
2. Pack one unit of each required item using `pack(item)` calls
3. Seal the box with `seal()` after confirming all required items are included

## Retrieved Lessons
- **Birthday card (c):** Required only if `birthday` is true (not applicable here)
- **Decorative ribbon (e) & Coaster (y):** Required only if `gift_wrap` is true (not applicable here)
- **Extra cushioning pad (f):** Required if `courier` is true (required here)
- **Cookies (b) & Tea (a):** Required if `first_order` is true (not applicable here)
- **Brand sticker (x):** Required if `member` is true (required here)
- **Tasting sample (d):** Conditional on `gift_wrap` (not applicable here)

## Execution Checklist
- **Check order attributes:** Confirm `courier` is true and `member` is true
- **Pack required items:**
  - Call `pack('f')` for Extra cushioning pad (required by courier)
  - Call `pack('x')` for Brand sticker (required by member)
- **Seal the box:** Call `seal()` after confirming only required items are present

## Cautions
- Do not include items based on unresolved conditions (e.g., tasting sample depends on gift_wrap)
- Verify exactly two attributes max per item (e.g., brand sticker only requires member status)
- Reserve one call for sealing (total of 3 calls: 2 packs + 1 seal)
- Avoid adding extra items beyond explicitly required ones

Current observations and environment feedback always override this skill.