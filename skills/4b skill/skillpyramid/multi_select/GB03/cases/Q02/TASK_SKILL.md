# Gift Box Packing for First Order Birthday with No Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a first-order birthday purchase with no gift wrap. The box must contain only the required items and no extras.

## Possible Strategies
1. **Identify required items** based on the order attributes: `birthday` and `first_order`.
2. **Pack** one unit of each required item.
3. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r20**: For first_order and member true, items a, b, d are required. However, member is false in this profile, so this skill does not apply.
- **multi-select-gb03-r16**: a is required when first_order is true, and d is required when courier is true. Since courier is false, d is not required.
- **multi-select-gb03-r13**: c (Birthday card) is required when birthday is true, and a is required when first_order is true.

## Execution Checklist
- **Check** if `birthday` is true: If yes, include `c` (Birthday card).
- **Check** if `first_order` is true: If yes, include `a` (Tea).
- **Avoid** packing items not explicitly required by the policy (e.g., b, d, e, f, x, y).
- **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Only include items required by `birthday` or `first_order` attributes.
- Do not add items like `b`, `d`, `e`, `f`, `x`, or `y` unless explicitly required by the policy.
- If the box contains extra items, sealing will result in `task_success`: false.
- Current observations and environment feedback always override this skill.