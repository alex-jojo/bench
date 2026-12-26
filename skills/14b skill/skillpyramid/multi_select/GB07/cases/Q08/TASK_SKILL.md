# Gift Box Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (courier, first_order, gift_wrap) and observed inclusions, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use conditional logic to determine required items based on order attributes.
2. Pack items a (Tea) and b (Cookies) if first_order is true.
3. Pack items e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap or courier is true, respectively.
4. Seal the box after verifying all required items are included and no extras are present.

## Retrieved Lessons
- **conditional-item-pack**: Packs items c, e, and f based on birthday, gift_wrap, and courier attributes. In this case, gift_wrap (e) and courier (f) are true, so these items are required.
- **multi-select-gb07-r03**: Packs items a (Tea) and b (Cookies) when first_order is true. Since first_order is true, these items are required.
- **multi-select-gb07-r02**: Suggests observed inclusions for a, b, and d, but no attribute rules for d. Since no attribute triggers d, it is not included.

## Execution Checklist
1. Check if first_order is true. If yes, pack **a (Tea)** and **b (Cookies)**.
2. Check if gift_wrap is true. If yes, pack **e (Decorative ribbon)**.
3. Check if courier is true. If yes, pack **f (Extra cushioning pad)**.
4. Ensure no other items (c, d, x, y) are packed as they are not required by current attributes.
5. Seal the box when all required items (a, b, e, f) are included and no extras are present.

## Cautions
- Do not assume item inclusion based on names (e.g., "Birthday card" is not required here as birthday is false).
- Avoid overpacking by strictly checking conditionals for each item.
- Ensure only one unit of each required item is packed.

Current observations and environment feedback always override this skill.