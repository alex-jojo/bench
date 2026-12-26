# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection and packing based on order attributes (birthday, first_order, member, gift_wrap, courier) for a fixed store policy.

## Possible Strategies
1. Use conditional-item-pack to handle items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on order attributes
2. Pack items a (Tea), b (Cookies), and d (Tasting sample) when first_order is true
3. Verify no items x (Brand sticker) or y (Coaster) are included
4. Seal the box when all required items are included with no extras

## Retrieved Lessons
- conditional-item-pack: Packs item c when birthday is true, item e when gift_wrap is true, and item f when courier is true
- multi-select-gb07-r02: Packs items a, b, d as observed when first_order is true
- multi-select-gb07-r03: Packs items a and b when first_order is true

## Execution Checklist
1. Check if first_order is true - if yes, pack items a (Tea), b (Cookies), and d (Tasting sample)
2. Check if birthday is true - if yes, pack item c (Birthday card)
3. Check if gift_wrap is true - if yes, pack item e (Decorative ribbon)
4. Check if courier is true - if yes, pack item f (Extra cushioning pad)
5. Ensure no items x (Brand sticker) or y (Coaster) are packed
6. Confirm only one unit of each required item is present
7. Call seal() when all requirements are met with no extra items

## Cautions
- Do not assume item requirements based on item names alone
- Verify against explicit policy rules rather than intuitive assumptions
- Ensure no extra copies are added beyond one unit per required item
- The presence of member status does not affect item selection in this profile
- Always check for conflicting rules between different retrieved skills

Current observations and environment feedback always override this skill.