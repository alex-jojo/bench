# Gift Box Packing Policy (Profile-11)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (birthday, courier, first_order, gift_wrap, member) and observed inclusions for profile-11, delegating conditional item packing to a shared atomic skill.

## Possible Strategies
1. Use conditional logic to pack items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on order attributes.
2. Pack items a (Tea) and b (Cookies) when first_order is true.
3. Seal the box when all required items are included (no extra items).

## Retrieved Lessons
- conditional-item-pack: Packs items c, e, and f based on order attributes (birthday, gift_wrap, courier).
- multi-select-gb07-r02: Uses conditional logic for gift box packing with profile-specific rules, including items a, b, and d when observed.

## Execution Checklist
1. Check if first_order is true. If yes, pack item a (Tea) and item b (Cookies).
2. Check if birthday is true. If yes, pack item c (Birthday card).
3. Check if gift_wrap is true. If yes, pack item e (Decorative ribbon).
4. Check if courier is true. If yes, pack item f (Extra cushioning pad).
5. Ensure no items x (Brand sticker), y (Coaster), or d (Tasting sample) are packed.
6. Seal the box when all required items are included (no extra items).

## Cautions
- Do not assume item requirements based on names alone; follow strict attribute-based rules.
- Verify that each item is required by exactly two attributes at most.
- Avoid adding items not specified by the packing policy.
- Ensure only one unit of each required item is packed.

Current observations and environment feedback always override this skill.