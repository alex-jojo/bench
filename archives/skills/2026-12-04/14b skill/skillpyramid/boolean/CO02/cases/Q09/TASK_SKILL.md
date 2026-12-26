# Path-to-Team Mapping Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order, aligning with the CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions (b, a, c/d/e) to determine team ownership, prioritizing conditions that match directory structures and file types.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritizes directory patterns for team assignment, emphasizing that paths starting with `sdk/tests/` are always assigned to `@example/quality`.
- **CO-co02-h10**: Confirms that paths starting with `sdk/tests/` are mapped to `@example/quality`, overriding other conditions like `models` or `.py` files.
- **path-to-team-mapping-evaluation**: Uses directory hierarchy for ownership determination, ensuring strict evaluation order (test paths first, then payments, then generated/tooling directories).

## Execution Checklist
1. **Check for test paths**: If the path starts with `sdk/tests/`, assign `@example/quality` immediately. This takes precedence over all other conditions.
2. **Check for payments module**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for generated/tooling directories**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`.
4. **Default fallback**: If none of the above apply, assign `@example/core`.

## Cautions
- **Evaluation order is critical**: Earlier conditions override later ones. Always check `sdk/tests/` paths first.
- **Filename extensions are not directly used**: `.py` files only determine the label if no other conditions apply.
- **Avoid assumptions**: The correct label remains unknown from feedback alone if the submitted label is incorrect. Always rely on the evaluation order and conditions.

Current observations and environment feedback always override this skill.