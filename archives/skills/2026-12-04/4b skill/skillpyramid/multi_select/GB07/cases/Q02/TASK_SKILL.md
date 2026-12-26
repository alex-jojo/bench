# Gift Packing for First Order with Birthday

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order birthday gift, following the store's fixed packing policy.

## Possible Strategies
1. Identify required items based on the current order attributes (birthday: true, first_order: true, member: false, gift_wrap: false, courier: false).
2. Pack one unit of each required item.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true.
- **Tasting sample (d)** is required when `first_order` is true.
- **Extra cushioning pad (f)** is required when `first_order` is true.
- **Coaster (y)** is required when `first_order` is true.
- **Birthday card (c)** is always required for birthday occasions.
- **Tasting sample (d)** is required for first_order, even if other attributes are false.

## Execution Checklist
1. **Pack** `c` (Birthday card) as it is required for `birthday: true`.
2. **Pack** `d` (Tasting sample) as it is required for `first_order: true`.
3. **Pack** `f` (Extra cushioning pad) as it is required for `first_order: true`.
4. **Pack** `y` (Coaster) as it is required for `first_order: true`.
5. **Seal** the box only after confirming the box contains exactly one unit of each required item (c, d, f, y) and no other items.

## Cautions
- Ensure no extra items are packed. Only pack items explicitly required by the current attributes.
- Verify that all required items are included based on attribute combinations. If any item is missing, the box will not meet the success criteria.
- Do not pack items that are not required by the current order attributes (e.g., `a`, `b`, `e`, `x`).
- The sealed box must contain exactly one unit of each required item with no extras or missing items.