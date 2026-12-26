# Gift Box Packing for First-Order Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for customers with first_order=true and courier=true attributes, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Identify required items based on order attributes (first_order and courier)
2. Pack each required item exactly once
3. Avoid unneeded items based on historical evidence
4. Seal the box only when all required items are included

## Retrieved Lessons
- From **multi-select-gb09-r09**: When courier=true, items a (Tea), b (Cookies), and f (Extra cushioning pad) are required. Packing e (Decorative ribbon) leads to failure.
- From **multi-select-gb09-r18**: For first_order=true and courier=true profiles, items a, b, and f are consistently required. Other items (c, d, e, x, y) are not needed under these conditions.
- From **multi-select-gb09-r16**: First_order=true confirms requirement of a (Tea) and b (Cookies), but courier=true adds requirement of f (Extra cushioning pad).

## Execution Checklist
1. Confirm order attributes: first_order=true and courier=true
2. Pack one unit of item a (Tea)
3. Pack one unit of item b (Cookies)
4. Pack one unit of item f (Extra cushioning pad)
5. Verify box contains exactly [a, b, f] with no duplicates or extras
6. Call seal() when all required items are included and no unneeded items are present

## Cautions
- Never pack items c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker), or y (Coaster) under these order attributes
- Ensure exactly one unit of each required item is packed
- Reserve one call for sealing the box
- If any unneeded items are accidentally packed, the task will fail despite correct required items
- This skill applies only to first_order=true and courier=true profiles; other attribute combinations may require different item sets

Current observations and environment feedback always override this skill.