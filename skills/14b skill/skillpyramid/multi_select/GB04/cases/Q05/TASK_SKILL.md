# Gift Box Packing for Profile-04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to the fixed packing policy for orders with gift_wrap: true, ensuring exactly one unit of each required item is included and no extraneous items.

## Possible Strategies
Determine required items based on order attributes using the fixed policy. Prioritize gift_wrap-related items (e.g., decorative ribbon) when gift_wrap is true. Avoid including items not explicitly required by the order attributes.

## Retrieved Lessons
- **multi-select-gb04-r08**: Include item `e` (Decorative ribbon) when `gift_wrap` is true. 
- **multi-select-gb04-r11**: Verify that no unneeded items (e.g., `c`, `d`, `f`, `x`, `y`) are included when their inclusion conditions are not met.
- **multi-select-gb04-r15**: Use conditional checks for item inclusion based on up to two attributes (e.g., `gift_wrap` alone triggers `e`).

## Execution Checklist
1. **Check order attributes**: Confirm `gift_wrap` is true (current profile: true).
2. **Pack required items**:
   - Pack `e` (Decorative ribbon) because `gift_wrap` is true.
   - Do not include items like `a`, `b`, `c`, `d`, `f`, `x`, or `y` since their inclusion conditions (e.g., `birthday`, `first_order`, `member`, `courier`) are not met.
3. **Seal the box** only when:
   - The box contains exactly one unit of `e` (no duplicates).
   - No unneeded items are present (e.g., `a`, `b`, `c`, `d`, `f`, `x`, `y`).

## Cautions
- Avoid including items not explicitly required by the order attributes (e.g., `a`, `b`, `c`, `d`, `f`, `x`, `y`).
- Verify that `e` is included when `gift_wrap` is true and excluded otherwise.
- Do not assume items are required unless explicitly triggered by the fixed policy.

Current observations and environment feedback always override this skill.