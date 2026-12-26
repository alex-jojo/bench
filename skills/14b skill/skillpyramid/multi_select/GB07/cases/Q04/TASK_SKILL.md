# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items determined by order attributes (birthday, gift_wrap, courier) and observed inclusions, ensuring exactly one unit of each required item.

## Possible Strategies
1. Use conditional logic for items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on order attributes
2. Follow observed inclusions for items a (Tea), b (Cookies), and d (Tasting sample) when applicable
3. Explicitly exclude unneeded items like x (Brand sticker) and y (Coaster)

## Retrieved Lessons
- From conditional-item-pack: Pack item c when birthday is true, item e when gift_wrap is true, and item f when courier is true
- From multi-select-gb07-r02: Items a, b, and d may be included based on observed patterns but require explicit attribute conditions
- From multi-select-gb07-r13: Strictly avoid packing items outside the conditional set {c, e, f} unless explicitly required

## Execution Checklist
1. Check order attributes:
   - If birthday is true, pack item c (Birthday card)
   - If gift_wrap is true, pack item e (Decorative ribbon)
   - If courier is true, pack item f (Extra cushioning pad)
2. Verify no other items (a, b, d, x, y) are packed unless explicitly required by order attributes
3. Ensure exactly one unit of each required item is packed
4. Call seal() when all requirements are met and no extraneous items are present

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" only required when birthday attribute is true)
- Never pack items x (Brand sticker) or y (Coaster) as they are explicitly excluded
- Only one unit of each required item is allowed
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.