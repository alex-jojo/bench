# Gift Box Packing Policy Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (courier, first_order, gift_wrap) and the store's fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against the current order attributes (courier, first_order, gift_wrap) to determine inclusion.
2. Pack exactly one unit of each required item.
3. Seal the box when all required items are included and no extras.

## Retrieved Lessons
- **multi-select-gb12-r03**: First-order and courier attributes require items a (Tea), b (Cookies), d (Tasting sample), and f (Extra cushioning pad).
- **multi-select-gb12-r20**: Gift-wrap (true) requires item e (Decorative ribbon).
- **multi-select-gb12-r19**: Birthday card (c) is only included if `birthday` is true (not applicable here).

## Execution Checklist
1. Confirm `first_order` is true: Pack one unit each of `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
2. Confirm `courier` is true: Pack one unit of `f` (Extra cushioning pad).
3. Confirm `gift_wrap` is true: Pack one unit of `e` (Decorative ribbon).
4. Ensure no extraneous items (e.g., `c`, `x`, `y`) are included.
5. Seal the box only when all required items (`a`, `b`, `d`, `e`, `f`) are present and no others.

## Cautions
- Do not assume item requirements based on unrelated attributes (e.g., `member` or `birthday` are not relevant here).
- Verify each item's inclusion criteria against exactly two attributes maximum (e.g., `gift_wrap` → `e`, `first_order` → `a`, `b`, `d`, `courier` → `f`).
- Ensure no duplicate items are packed.
- Confirm sealing only when all required items are present.

Current observations and environment feedback always override this skill.