# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing and sealing for orders with defined attributes (birthday, first_order, gift_wrap, courier).

## Possible Strategies
1. Identify required items based on order attributes:
   - **Birthday**: Requires "Birthday card" (c) when `birthday` is true.
   - **Gift wrap**: Requires "Decorative ribbon" (e) when `gift_wrap` is true.
   - **First order**: Requires "Tea" (a), "Cookies" (b), "Tasting sample" (d), and "Extra cushioning pad" (f) when `first_order` is true.
   - **Courier**: Requires "Tasting sample" (d) and "Extra cushioning pad" (f) when `courier` is true.

2. Pack exactly one unit of each required item.
3. Seal the box only when the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Attribute-driven inclusion**: Items are required based on attribute combinations (e.g., `first_order` and `courier` together require a, b, d, f).
- **Fixed packing rules**: Items are required by up to two attributes, not item names.
- **Sealing conditions**: Only seal when the box contains exactly one unit of each required item and no extras.

## Execution Checklist
1. **Check attributes**:
   - `birthday` is true → pack **c (Birthday card)**.
   - `gift_wrap` is true → pack **e (Decorative ribbon)**.
   - `first_order` is true → pack **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, **f (Extra cushioning pad)**.
   - `courier` is true → pack **d (Tasting sample)**, **f (Extra cushioning pad)**.

2. **Pack items**:
   - `pack(a)`
   - `pack(b)`
   - `pack(c)`
   - `pack(d)`
   - `pack(e)`
   - `pack(f)`

3. **Seal the box**:
   - `seal()`

## Cautions
- Only include items required by up to two attributes (e.g., `first_order` and `courier` together require a, b, d, f).
- Avoid adding unneeded items (e.g., `x (Brand sticker)` or `y (Coaster)` are not required in this profile).
- Ensure exactly one unit of each required item is packed before sealing.
- Current observations and environment feedback always override this skill.