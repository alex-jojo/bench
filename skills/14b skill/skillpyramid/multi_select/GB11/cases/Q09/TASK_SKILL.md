# Birthday-Member Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a store member with a first order, birthday occasion, and gift wrap request using courier delivery.

## Possible Strategies
1. Include birthday-specific items (c) based on the birthday attribute.
2. Add decorative ribbon (e) for gift wrapping.
3. Pack standard items (a, b, d) for first orders.
4. Include cushioning (f) for courier delivery.
5. Exclude non-relevant items (x, y) based on historical patterns.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: Items a, b, d are standard for first orders, but birthday overrides non-birthday rules.
- **multi-select-gb11-r19**: Gift wrap (e) is required when gift_wrap is true.
- **multi-select-gb11-r01**: Courier delivery (f) is required when courier is true.
- **multi-select-gb11-r04**: Birthday card (c) is required when birthday is true.

## Execution Checklist
1. Confirm order attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true.
2. Pack item **c** (Birthday card) for birthday occasion.
3. Pack item **e** (Decorative ribbon) for gift wrap.
4. Pack items **a** (Tea), **b** (Cookies), and **d** (Tasting sample) for first_order=true.
5. Pack item **f** (Extra cushioning pad) for courier delivery.
6. Avoid packing **x** (Brand sticker) or **y** (Coaster) as they are not required for this profile.
7. Use `pack(item)` for each required item (c, e, a, b, d, f).
8. Seal the box with `seal()` after all required items are packed exactly once.

## Cautions
- Verify that no items are added beyond c, e, a, b, d, f.
- Ensure sealing occurs only after all required items are packed.
- Do not assume item requirements based on attributes not explicitly tied to them (e.g., member status does not require x).
- If historical data conflicts, prioritize explicit attribute links (e.g., birthday → c, courier → f).

Current observations and environment feedback always override this skill.