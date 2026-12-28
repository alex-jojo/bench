# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, courier, first_order) and seal the box.

## Possible Strategies
1. **Evaluate Attributes**: Check the truth values of `birthday`, `courier`, and `first_order`.
2. **Determine Required Items**: 
   - **Birthday card (c)**: Required when `birthday` is true.
   - **Tasting sample (d)**: Required when `courier` is true.
   - **Extra cushioning pad (f)**: Required when `courier` is true.
   - **Brand sticker (x)**: Required when `courier` is true.
3. **Pack Items**: Use `pack(item)` for each required item.
4. **Seal Box**: Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **c (Birthday card)**: Required when `birthday` is true (confirmed in this case).
- **d (Tasting sample), f (Extra cushioning pad), x (Brand sticker)**: Required when `courier` is true (confirmed in this case).

## Execution Checklist
- **Check Attributes**: Confirm `birthday` is true, `courier` is true, and `first_order` is true.
- **Pack Items**: 
  - Call `pack('c')` for the birthday card.
  - Call `pack('d')` for the tasting sample.
  - Call `pack('f')` for the extra cushioning pad.
  - Call `pack('x')` for the brand sticker.
- **Seal Box**: Call `seal()` only after all required items are packed once and no extras are added.

## Cautions
- **Avoid Extra Items**: Do not pack items not explicitly required by the attributes (e.g., `a`, `b`, `e`, `y`).
- **Exact Matching**: The sealed box must contain exactly one unit of each required item and no others.
- **Attribute-First Logic**: Packing decisions are strictly based on attribute values, not names.
- **Sealing Timing**: Reserve the final call to `seal()` only after all required items are packed once.