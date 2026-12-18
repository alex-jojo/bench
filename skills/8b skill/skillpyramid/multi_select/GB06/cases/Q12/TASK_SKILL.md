# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes like `birthday`, `courier`, and `first_order`, then pack and seal the box according to the store's fixed policy.

## Possible Strategies
1. **Identify required items** based on order attributes:
   - **Birthday card (c)**: Required if `birthday` is true ✅
   - **Tasting sample (d)**: Required if `first_order` is true ✅
   - **Cookies (b)**: Required if `first_order` is true ✅
   - **Tea (a)**: Required if `first_order` is true ✅
   - **Extra cushioning pad (f)**: Required if `courier` is true ✅
   - **Decorative ribbon (e)**: Not required (gift_wrap is false)
   - **Brand sticker (x)**: Not required (member is false)
   - **Coaster (y)**: Excluded (no confirmed requirement)

2. **Pack exactly one unit** of each required item in any order.

3. **Seal the box** after confirming all required items are included and no extras exist.

## Retrieved Lessons
- **Birthday card (c)** is mandatory for `birthday=true`.
- **Extra cushioning pad (f)** is required for `courier=true`.
- **Tasting sample (d)** and **cookies (b)** are required for `first_order=true`.
- **Tea (a)** is required for `first_order=true` or `member=true`.
- **Coaster (y)** is uncertain and excluded unless explicitly confirmed by untested attributes.

## Execution Checklist
- **Check order attributes**: Confirm `birthday=true`, `courier=true`, `first_order=true`.
- **Pack items** in this order (any order is acceptable):
  - `pack(a)` for Tea
  - `pack(b)` for Cookies
  - `pack(c)` for Birthday card
  - `pack(d)` for Tasting sample
  - `pack(f)` for Extra cushioning pad
- **Verify box contents**: Ensure exactly one unit of each required item (a, b, c, d, f).
- **Seal the box**: Call `seal()` when the box contains only required items.

## Cautions
- **Do not include** `y` (coaster) unless explicitly required by untested attributes.
- **Avoid adding extras** like `e` (decorative ribbon) or `x` (brand sticker) unless confirmed.
- **Reserve one call** for sealing; ensure all required items are packed before finalizing.
- **Double-check** that no items are missing or duplicated in the box.