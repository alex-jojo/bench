# Pack Gift Items Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs required items for a gift box according to order attributes: birthday, courier, gift_wrap, first_order. Ensures exactly one unit of each required item based on attribute evaluations.

## Possible Strategies
1. **Evaluate Attributes**: Check each shelf item against the order's birthday, courier, gift_wrap, and first_order attributes to determine inclusion.
2. **Apply Policy**: Use the fixed policy to determine which items are required based on up to two attributes.
3. **Pack Items**: Use `pack(item)` to add one unit of each required item.
4. **Seal Box**: Call `seal()` when the box contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **Attribute-Driven Policy**: Items are required based on up to two attributes (birthday, courier, gift_wrap, first_order).
- **Fixed Policy**: The store uses a fixed packing policy; items are not removed after packing.
- **Exact Matching**: The sealed box must contain exactly one unit of each required item and no extras.

## Execution Checklist
- **Check Attributes**: 
  - Birthday is true → include "Birthday card" (c).
  - Courier is true → include "Tasting sample" (d), "Extra cushioning pad" (f).
  - Gift_wrap is true → include "Decorative ribbon" (e), "Coaster" (y).
  - First_order is true → include "Brand sticker" (x).
- **Pack Required Items**: 
  - Use `pack("c")`, `pack("d")`, `pack("f")`, `pack("e")`, `pack("y")`, `pack("x")`.
- **Seal Box**: 
  - Call `seal()` only when the box contains exactly one unit of each required item (c, d, f, e, y, x).

## Cautions
- **Policy Constraints**: Items are required based on up to two attributes. Do not assume items are required based on attribute names alone.
- **Exact Matching**: Missing required items or extra items invalidate the sealed box.
- **Sealing Rules**: Sealing is only allowed when the box contains exactly one unit of each required item.
- **Environment Feedback**: Current observations and environment feedback always override this skill.