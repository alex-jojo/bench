# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (member, gift_wrap) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. **Evaluate order attributes** to identify required items:
   - **member** is true → pack **a (Tea)** and **b (Cookies)**.
   - **gift_wrap** is true → pack **d (Tasting sample)** and **e (Decorative ribbon)**.
2. **Pack exactly one unit** of each identified item.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Uses order attributes to determine required items and seals when exactly one unit of each is packed.
- **multi-select-gb12-r15**: Requires **d (Tasting sample)** when **gift_wrap** is true and includes **a (Tea)** and **b (Cookies)** when **member** is true.
- **multi-select-gb12-r17**: Requires **e (Decorative ribbon)** when **gift_wrap** is true and **a (Tea)** when **birthday** and **gift_wrap** are true.

## Execution Checklist
1. **Check order attributes**:
   - **member** is true → pack **a** and **b**.
   - **gift_wrap** is true → pack **d** and **e**.
2. **Pack items**:
   - Call `pack("a")` (Tea)
   - Call `pack("b")` (Cookies)
   - Call `pack("d")` (Tasting sample)
   - Call `pack("e")` (Decorative ribbon)
3. **Verify box contents**:
   - Ensure the box contains exactly one unit of **a**, **b**, **d**, and **e**.
   - No other items (c, f, x, y) are packed.
4. **Seal the box**:
   - Call `seal()` only when the box meets the exact item count criteria.

## Cautions
- **Do not pack extra items**: Items like **c (Birthday card)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)** are not required in this profile.
- **Verify item counts**: Ensure each required item is packed exactly once before sealing.
- **Policy constraints**: Items are required based on at most two attributes. Member and gift_wrap are the only relevant attributes here.
- **Current profile**: Gift wrap and member are true, so **a**, **b**, **d**, and **e** are required.