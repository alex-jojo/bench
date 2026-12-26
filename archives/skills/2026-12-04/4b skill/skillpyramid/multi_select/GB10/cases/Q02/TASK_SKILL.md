# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on customer order attributes and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate each shelf item against the five attributes (birthday, first_order, gift_wrap, courier, member) to determine if it's required.
2. Pack items based on the following rules:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements:
     - c (Birthday card) if birthday is true
     - e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap is true
     - d (Tasting sample) if courier is true
     - x (Brand sticker) if member is true
     - y (Coaster) if first_order is true
3. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required items**: a (Tea) and b (Cookies) are always packed.
- **Conditional requirements**: 
  - c (Birthday card) is required when `birthday` is true.
  - y (Coaster) is required when `first_order` is true.
- **Excluded items**: e (Decorative ribbon), f (Extra cushioning pad), d (Tasting sample), x (Brand sticker) are not required in this profile.

## Execution Checklist
1. **Check attributes**: 
   - `birthday` is true → pack c (Birthday card).
   - `first_order` is true → pack y (Coaster).
   - `gift_wrap` is false → no ribbon or cushioning.
   - `courier` is false → no tasting sample.
   - `member` is false → no brand sticker.
2. **Pack required items**:
   - `pack(a)` for Tea (always required)
   - `pack(b)` for Cookies (always required)
   - `pack(c)` for Birthday card (birthday is true)
   - `pack(y)` for Coaster (first_order is true)
3. **Seal the box**:
   - Only call `seal()` after confirming the box contains exactly one unit of each required item (a, b, c, y) and no others.

## Cautions
- Ensure items are only packed if required by up to two attributes.
- Avoid packing items not explicitly required by attribute conditions.
- Only seal when all required items are present and no extras are included.
- If any required item is missing, the box will not seal successfully.