# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal the gift box based on order attributes (birthday, courier, first order, gift wrap, member) to include exactly one unit of each required shelf item.

## Possible Strategies
1. **Evaluate Attributes**: Check each attribute's truth value (true/false).
2. **Pack Required Items**:
   - **Birthday**: Include `c` (Birthday card) if `birthday` is true.
   - **Gift Wrap**: Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - **Courier**: Include `d` (Tasting sample), `f` (Extra cushioning pad), and `x` (Brand sticker) if `courier` is true.
   - **First Order**: Include `a` (Tea) and `b` (Cookies) if `first_order` is true.
   - **Member**: Include `x` (Brand sticker) if `member` is true.
3. **Seal Box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **Birthday card (c)** is required only when `birthday` is true.
- **Decorative ribbon (e)** is required when `gift_wrap` is true.
- **Tasting sample (d)**, **Extra cushioning pad (f)**, and **Brand sticker (x)** are required when `courier` is true.
- **Tea (a)** and **Cookies (b)** are required when `first_order` is true.
- **Brand sticker (x)** is required when `member` is true.

## Execution Checklist
- **Check Attributes**: Confirm `birthday`, `courier`, `first_order`, `gift_wrap`, and `member` are true.
- **Pack Items**:
  - Call `pack("a")` for Tea (first_order is true).
  - Call `pack("b")` for Cookies (first_order is true).
  - Call `pack("c")` for Birthday card (birthday is true).
  - Call `pack("d")` for Tasting sample (courier is true).
  - Call `pack("e")` for Decorative ribbon (gift_wrap is true).
  - Call `pack("f")` for Extra cushioning pad (courier is true).
  - Call `pack("x")` for Brand sticker (member is true).
- **Seal Box**: Call `seal()` after confirming the box contains exactly one unit of each required item.

## Cautions
- Ensure no extra items are packed (e.g., Coaster `y` is never required).
- Verify that all required items are included based on the fixed packing policy.
- Do not add items not explicitly required by the attributes.
- The box must contain exactly one unit of each required item and no extras.