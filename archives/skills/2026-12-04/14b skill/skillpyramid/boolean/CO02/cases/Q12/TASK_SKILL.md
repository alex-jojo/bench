# Path-to-Team Mapping Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order.

## Possible Strategies
Evaluate path components in strict order: check for `sdk/tests/` first, then `payments` modules, then generated/tooling directories, and finally `.py` files.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritized evaluation of directory patterns ensures `sdk/tests/` paths always map to `@example/quality`, even with `generated` directories.
- **CO-co02-h08**: Confirmed that `sdk/tests/` paths override other conditions like `generated` directories.
- **CO-co02-h16**: Emphasized that `generated` directories map to `@example/sdk-tooling` only if earlier conditions (like `sdk/tests/`) are false.

## Execution Checklist
1. **Check for `sdk/tests/` prefix**:
   - If true, assign `@example/quality` immediately (this takes precedence over all other conditions).
2. **Check for `payments` directory**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for `generated`, `v2`, or `models` directories**:
   - If any of these appear at any depth in the path, assign `@example/sdk-tooling`.
4. **Check for `.py` filename**:
   - If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default fallback**:
   - If none of the above apply, assign `@example/core`.

## Cautions
- **Strict Evaluation Order**: Earlier conditions override later ones. Never evaluate `generated` directories unless `sdk/tests/` and `payments` checks are false.
- **`sdk/tests/` Precedence**: Paths starting with `sdk/tests/` always map to `@example/quality`, even if they contain `generated` or `models` directories.
- **Generated Directories**: Only relevant if `sdk/tests/` and `payments` conditions are false. They do not override `sdk/tests/` paths.

Current observations and environment feedback always override this skill.