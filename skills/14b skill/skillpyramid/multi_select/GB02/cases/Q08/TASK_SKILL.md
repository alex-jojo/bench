# Gift Box Packing for Birthday Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for orders marked as birthday occasions, ensuring exactly one unit of each required item and no extras.

## Possible Strategies
- Use order attributes to determine required items (e.g., `birthday: true` triggers specific inclusions).
- Prioritize items confirmed by multiple trajectories (e.g., `a`, `b`, and `c` are required under birthday conditions).
- Avoid items explicitly ruled out by historical failures (e.g., `x`, `y`, and `d`).

## Retrieved Lessons
- **multi-select-gb02-r08**: Confirms `c (Birthday card)` is required when `birthday: true`.
- **multi-select-gb02-r15**: Establishes `a (Tea)` and `b (Cookies)` are always required regardless of other attributes.
- **multi-select-gb02-r06**: Highlights that unneeded items like `x` and `y` must be excluded to avoid task failure.

## Execution Checklist
1. **Pack `a (Tea)`** – Required for all orders (confirmed by multiple trajectories).
2. **Pack `b (Cookies)`** – Required for all orders (confirmed by multiple trajectories).
3. **Pack `c (Birthday card)`** – Required when `birthday: true` (confirmed by R08).
4. **Do not pack `x (Brand sticker)`**, `y (Coaster)`, `d (Tasting sample)`, or `f (Extra cushioning pad)` – No evidence of necessity in birthday profiles.
5. **Seal the box** only after exactly one unit of `a`, `b`, and `c` is in the box, with no other items.

## Cautions
- Do not assume items are required based on names (e.g., `c` is not automatically required for all birthdays).
- Avoid including items not explicitly confirmed by historical data (e.g., `e` and `f` are untested in birthday profiles).
- Task failure may occur if extra items are included, even if required items are present.

Current observations and environment feedback always override this skill.