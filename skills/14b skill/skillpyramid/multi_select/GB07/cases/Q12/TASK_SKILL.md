# Gift Box Policy for Conditional Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (birthday, courier, first_order, gift_wrap) using conditional rules, ensuring exactly one unit of each required item is included and no unneeded items.

## Possible Strategies
1. Use conditional rules to determine required items based on order attributes.
2. Pack items a (Tea) and b (Cookies) when first_order is true.
3. Pack item c (Birthday card) when birthday is true.
4. Pack item e (Decorative ribbon) when gift_wrap is true.
5. Pack item f (Extra cushioning pad) when courier is true.
6. Seal the box only after all required items are packed and no extra items are present.

## Retrieved Lessons
- **conditional-item-pack**: Packs items c, e, and f based on the truth of birthday, gift_wrap, or courier attributes.
- **multi-select-gb07-r02**: Uses conditional logic for gift box packing, including items a, b, d as observed when relevant attributes are true.
- **multi-select-gb07-r03**: Packs items a and b when first_order is true, and delegates conditional packing of items c, e, and f to the conditional-item-pack skill.

## Execution Checklist
1. Check if first_order is true. If yes, pack **a (Tea)** and **b (Cookies)**.
2. Check if birthday is true. If yes, pack **c (Birthday card)**.
3. Check if gift_wrap is true. If yes, pack **e (Decorative ribbon)**.
4. Check if courier is true. If yes, pack **f (Extra cushioning pad)**.
5. Ensure no items **d (Tasting sample)**, **x (Brand sticker)**, or **y (Coaster)** are included.
6. Call `seal()` only when exactly one unit of each required item is in the box and no extra items are present.

## Cautions
- Do not assume item requirements based on names alone; verify against order attributes and policy.
- Avoid adding extra copies or unneeded items (e.g., d, x, y).
- Ensure sealing occurs only after all required items are packed and no unneeded items are included.
- If an item is not explicitly required by the current order attributes, it should not be packed.

Current observations and environment feedback always override this skill.