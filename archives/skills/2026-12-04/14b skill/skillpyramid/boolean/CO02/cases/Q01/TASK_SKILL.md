# Path-to-Team Mapping Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order.

## Possible Strategies
Evaluate path components in strict hierarchical order: 
1. Check if the path starts with `sdk/tests/` → assign `@example/quality`
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → assign `@example/payments`
3. Check for presence of `generated`, `v2`, or `models` in any directory → assign `@example/sdk-tooling`
4. Default to `@example/core` if no conditions apply

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritize test paths (`sdk/tests/`) over other conditions.
- **path-to-team-mapping-evaluation**: Confirm evaluation order: test paths first, then payments module, then generated/tooling directories.
- **CO-co02-h08**: Test paths (`sdk/tests/`) override other conditions like `generated` or `models`.
- **CO-co02-h10**: Paths starting with `sdk/tests/` must be labeled `@example/quality` regardless of other components.
- **CO-co02-h04**: Avoid mapping `generated`/`v2` to `@example/payments` unless explicitly confirmed.

## Execution Checklist
1. **Check for test paths**: If the path starts with `sdk/tests/`, assign `@example/quality` immediately.
2. **Check for payments module**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for generated/tooling directories**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`.
4. **Check for Python files**: If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default fallback**: If none of the above apply, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order: test paths first, then payments, then generated/tooling.
- Avoid filename content analysis unless explicitly required (e.g., `.py` only applies after all other conditions fail).
- `sdk/tests/` paths always map to `@example/quality` regardless of other components.
- `@example/core` is the fallback only when no other conditions apply.

Current observations and environment feedback always override this skill.