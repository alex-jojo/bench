# Gift Box Packing for Courier Delivery with Birthday and Member Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the store's fixed policy for orders with birthday, courier delivery, and member status.

## Possible Strategies
1. Identify required items based on the current order attributes (birthday, courier, member).
2. Pack each required item exactly once.
3. Seal the box only when all required items are included and no unneeded items are present.

## Retrieved Lessons
- **include-extra-cushioning-pad-for-courier**: Add item f (Extra cushioning pad) when courier delivery is requested.
- **multi-select-gb08-r09**: Pack item c (Birthday card) when birthday is true and include item f when courier is true.

## Execution Checklist
1. Check order attributes:
   - `birthday` is true → include item c (Birthday card)
   - `courier` is true → include item f (Extra cushioning pad)
   - `member` is true → no explicit item requirements in current context
2. Pack item c (Birthday card) once.
3. Pack item f (Extra cushioning pad) once.
4. Ensure no other items are added (e.g., a, b, d, e, x, y).
5. Seal the box when exactly one unit of each required item (c and f) is present.

## Cautions
- Do not assume items are required based on their names alone; follow the store's fixed policy.
- Verify required items strictly based on the specific combination of order attributes.
- If uncertain about item inclusion, avoid adding unneeded items to prevent task failure.

Current observations and environment feedback always override this skill.