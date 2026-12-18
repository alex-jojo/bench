# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes and pack exactly one unit of each required shelf item, then seal the box.

## Possible Strategies
1. Evaluate order attributes (birthday, gift_wrap, etc.)
2. Identify required shelf items based on gift_wrap status
3. Pack one unit of each required item
4. Seal the box when all required items are included

## Retrieved Lessons
- **Gift Wrap Condition**: When `gift_wrap` is true, include **a (Tea)**, **b (Cookies)**, and **e (Decorative ribbon)**. 
- **Birthday Card**: Only include **c (Birthday card)** if `birthday` is true. Since `birthday` is false, it is excluded.
- **Extra Cushioning Pad**: Include **f (Extra cushioning pad)** only if `courier` is true. Since `courier` is false, it is excluded.
- **Brand Sticker & Coaster**: These items are not explicitly required for this profile based on historical records and current attributes.

## Execution Checklist
1. **Check Order Attributes**: Confirm `gift_wrap` is true, `birthday` is false, `first_order` is false, `member` is false, and `courier` is false.
2. **Pack Required Items**:
   - Call `pack("a")` for Tea
   - Call `pack("b")` for Cookies
   - Call `pack("e")` for Decorative ribbon
3. **Verify Box Contents**: Ensure the box contains exactly one unit of each required item (a, b, e) and no others.
4. **Seal the Box**: Call `seal()` after confirming the box contains exactly the required items.

## Cautions
- Avoid including **c (Birthday card)**, **d (Tasting sample)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, or **y (Coaster)** unless explicitly required by other attributes (e.g., `first_order`, `member`, or `courier`).
- Ensure no extra items are packed; the box must contain exactly one unit of each required item.
- Reserve one call to seal the box after confirming all required items are included.

Current observations and environment feedback always override this skill.