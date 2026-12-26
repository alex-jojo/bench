# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based gift box composition for orders with defined attributes (birthday, first_order, member, gift_wrap, courier) that determine item inclusion.

## Possible Strategies
Evaluate each shelf item against order attributes to determine if it should be included in the box. Items are required based on up to two attributes. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **attribute-driven-gift-box-packing-pattern**: High-level pattern for attribute-based gift box composition.
- **gift-box-packing-attribute-pattern**: High-level pattern for attribute-based gift box composition.
- **multi-select-gb04-r01**: Gift box packing rules for Profile-21, which includes items based on birthday, first_order, and courier attributes.

## Execution Checklist
1. **Check order attributes**: 
   - `birthday` is false → no c (Birthday card)
   - `first_order` is false → no a (Tea), b (Cookies), y (Coaster)
   - `courier` is false → no d (Tasting sample), f (Extra cushioning pad)
   - `gift_wrap` is true → include e (Decorative ribbon)
   - `member` is false → no x (Brand sticker)
2. **Pack exactly one unit of each required item**:
   - Pack `e` (Decorative ribbon)
3. **Seal the box**:
   - Only seal when the box contains exactly one unit of each required item and no others.

## Cautions
- Ensure no extra items are packed.
- Only pack items required by the order attributes.
- Verify the box is empty before sealing.
- Current observations and environment feedback always override this skill.