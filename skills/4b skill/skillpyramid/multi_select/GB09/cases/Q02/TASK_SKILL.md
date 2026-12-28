# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a birthday order with first purchase attributes, ensuring exactly one unit of each required item is included and the box is sealed correctly.

## Possible Strategies
1. Identify required items based on the birthday and first_order attributes.
2. Pack each required item once using the `pack(item)` command.
3. Seal the box after all required items are packed using the `seal()` command.

## Retrieved Lessons
- For first_order and birthday attributes, the store requires: tea (a), cookies (b), tasting sample (d), and brand sticker (x).
- Ensure no extra items are packed beyond the required ones.

## Execution Checklist
- Check that birthday and first_order attributes are true.
- Pack item a (Tea) once.
- Pack item b (Cookies) once.
- Pack item d (Tasting sample) once.
- Pack item x (Brand sticker) once.
- Call `seal()` only after all required items are packed.

## Cautions
- Do not pack items not required by the attributes (e.g., birthday card, decorative ribbon, extra cushioning pad, coaster).
- Ensure the box contains exactly one unit of each required item and no others.
- Current observations and environment feedback always override this skill.