# Gift Box Packing with Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for non-birthday orders with gift wrap enabled, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Identify required items based on the presence of `gift_wrap: true` and absence of `birthday: true`.
2. Use observed patterns from historical records where `gift_wrap: true` correlates with specific items.
3. Avoid items not explicitly tied to the current order attributes.

## Retrieved Lessons
- **standard-non-birthday-gift-box-packing**: For non-birthday orders, items `a`, `b`, and `d` are included if `first_order`, `member`, or `courier` are true. None apply here, so they are excluded.
- **multi-select-gb11-r19**: `e` (Decorative ribbon) is likely required for `gift_wrap: true`. Task failure in this profile suggests additional constraints but confirms `e` as a key item.
- **multi-select-gb11-r08**: When `gift_wrap: true`, items `a`, `b`, `d`, and `e` were included. However, this profile lacks `first_order: true`, so only `e` is valid here.

## Execution Checklist
1. Confirm `birthday: false` and `gift_wrap: true` from the order.
2. Exclude items `a`, `b`, and `d` since `first_order`, `member`, and `courier` are all false.
3. Include **exactly one unit of `e` (Decorative ribbon)** based on `gift_wrap: true`.
4. Seal the box after packing only required items (no extras or omissions).

## Cautions
- Do not include items like `c` (Birthday card) for non-birthday orders.
- Avoid assuming `d` (Tasting sample) is required without explicit attribute linkage.
- Task failure in historical records suggests `e` may have additional untested constraints, but it is the only confirmed item for `gift_wrap: true`.

Current observations and environment feedback always override this skill.