# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs items according to specific order attributes when their conditions are met.

## Possible Strategies
- Identify required items based on order attributes (birthday, courier, member)
- Pack exactly one unit of each required item
- Seal the box when all required items are packed

## Retrieved Lessons
- **attribute-driven-packing**: Packs items based on order attributes when their conditions are met
- **multi-select-gb06-r04**: Requires `c` (Birthday card) when `birthday` is true, `x` (Brand sticker) when `courier` is true
- **multi-select-gb06-r05**: Requires `a` (Tea) and `b` (Cookies) when `member` is true
- **multi-select-gb06-r08**: Requires `f` (Extra cushioning pad) when `courier` is true
- **multi-select-gb06-r19**: Requires `a` (Tea) and `b` (Cookies) when `member` is true and `birthday` is true

## Execution Checklist
1. Check if `birthday` is true → pack `c` (Birthday card)
2. Check if `courier` is true → pack `x` (Brand sticker)
3. Check if `member` is true → pack `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad)
4. Ensure exactly one unit of each required item and no extras
5. Seal the box only when the box contains exactly the required items

## Cautions
- Assumes fixed packing policy
- May require adjusting based on environmental feedback
- `y` (Coaster) is never required in this profile
- `e` (Decorative ribbon) is not required as `gift_wrap` is false
- `d` (Tasting sample) and `f` (Extra cushioning pad) are required based on `courier` and `member` attributes