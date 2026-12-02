# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift box composition for orders with defined attributes (birthday, first_order, member, gift_wrap, courier).

## Possible Strategies
1. Evaluate order attributes to determine required items:
   - `member` true → include x (Brand sticker)
   - `courier` true → include d (Tasting sample), f (Extra cushioning pad)
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- `member` true requires x (Brand sticker)
- `courier` true requires d (Tasting sample) and f (Extra cushioning pad)
- No items are required beyond these attributes in this profile

## Execution Checklist
1. Check order attributes: member=true, courier=true
2. Pack d (Tasting sample)
3. Pack f (Extra cushioning pad)
4. Pack x (Brand sticker)
5. Seal the box after all required items are packed

## Cautions
- Only include items explicitly required by the attributes
- Ensure exactly one unit of each required item
- Do not add extra items beyond those required by the attributes
- Verify that the box contains no extra or missing items before sealing