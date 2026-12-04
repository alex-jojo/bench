# Gift Box Conditional Pack Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift Box Packing with Conditional Item Selection based on order attributes (member, courier, gift_wrap)

## Possible Strategies
1. Evaluate each shelf item against the order's attributes to determine inclusion
2. Pack exactly one unit of each required item
3. Seal the box when all required items are packed

## Retrieved Lessons
- **multi-select-gb10-r18**: Atomic reuse of gift box packing logic for profile attributes, confirming that courier requires item `f` (Extra cushioning pad) and gift_wrap requires item `e` (Decorative ribbon)
- **multi-select-gb10-r01**: Conditional inclusion of items based on courier status, confirming item `f` is required when courier is true
- **multi-select-gb10-r13**: Exact unit counting for required items, confirming gift_wrap requires item `e` and gift_wrap or first_order requires item `b` (Cookies)

## Execution Checklist
1. Check order attributes: `courier`, `gift_wrap`, `member` (all true in this case)
2. Pack item `c` (Birthday card) if `courier` is true (courier = true)
3. Pack item `f` (Extra cushioning pad) if `courier` is true (courier = true)
4. Pack item `e` (Decorative ribbon) if `gift_wrap` is true (gift_wrap = true)
5. Pack item `b` (Cookies) if `gift_wrap` or `first_order` is true (gift_wrap = true)
6. Ensure no extra items are packed (e.g., `a`, `d`, `x`, `y`)
7. Seal the box only when exactly one unit of each required item (`c`, `f`, `e`, `b`) is present

## Cautions
- Avoid adding extra copies of items (e.g., multiple `c`, `f`, etc.)
- Ensure all required items are included based on attribute rules (e.g., `e` for gift_wrap, `b` for gift_wrap)
- Verify no items are omitted that should be included per the packing policy (e.g., `c` for courier, `f` for courier)
- Do not include unneeded items (e.g., `a`, `d`, `x`, `y` unless explicitly required by attributes)

Current observations and environment feedback always override this skill.