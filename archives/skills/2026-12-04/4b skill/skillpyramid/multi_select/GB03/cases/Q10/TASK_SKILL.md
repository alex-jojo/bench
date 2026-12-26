# Pack and Seal Gift Box for Birthday, Member, and Courier Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box for an order with `birthday: true`, `member: true`, and `courier: true` attributes, ensuring exactly one unit of each required item.

## Possible Strategies
1. **Identify required items** based on the order attributes: `birthday`, `member`, and `courier`.
2. **Pack each required item once** using the `pack(item)` tool.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r16**: Courier delivery requires `f (Extra cushioning pad)`. Birthday and member attributes require `c (Birthday card)` and `b (Cookies)`.
- **multi-select-gb03-r09**: Member status requires `b (Cookies)`, and courier status requires `d (Tasting sample)` and `f (Extra cushioning pad)`.
- **multi-select-gb03-r13**: Birthday status requires `c (Birthday card)`.

## Execution Checklist
1. **Check attributes**: Confirm `birthday: true`, `member: true`, and `courier: true`.
2. **Pack required items**:
   - `b (Cookies)` for `member: true`.
   - `c (Birthday card)` for `birthday: true`.
   - `d (Tasting sample)` for `courier: true`.
   - `f (Extra cushioning pad)` for `courier: true`.
3. **Seal the box**:
   - Ensure the box contains exactly one unit of `b`, `c`, `d`, and `f`.
   - No other items (e.g., `a`, `e`, `x`, `y`) should be present.

## Cautions
- Only pack items explicitly required by up to two attributes (e.g., `b` for `member`, `c` for `birthday`, `d` and `f` for `courier`).
- Avoid extra items or multiple copies. The box must contain exactly one unit of each required item.
- If the box contains unneeded items (e.g., `a`, `e`, `x`, `y`), the final seal will fail.
- Current observations and environment feedback always override this skill.