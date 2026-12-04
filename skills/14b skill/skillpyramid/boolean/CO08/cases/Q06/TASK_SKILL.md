# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file in the repository based on its path using a hierarchical evaluation of conditions.

## Possible Strategies
Evaluate conditions in order of precedence:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (highest priority).
2. If not, check if the path starts with `sdk/tests/`.
3. If not, check for `generated`, `v2`, or `models` directories at any depth **and** if the filename ends with `.py`.
4. Default to `@example/core` if none of the above apply.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Confirms that `v2` and `.py` files under `sdk/src/` map to `@example/sdk-tooling` unless overridden by higher-priority conditions.
- **CO-co08-h08**: Demonstrates that `sdk/src/` paths with `v2` and `.py` files are assigned to `@example/sdk-tooling`.
- **CO-co08-h10**: Emphasizes that `payments` in `sdk/src/` or `sdk/tests/` takes precedence over other conditions.

## Execution Checklist
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/`:
   - If true, assign to `@example/payments`.
2. **If not**, check if the path starts with `sdk/tests/`:
   - If true, evaluate nested conditions (e.g., `generated`, `models`, or `v2` directories and file type).
3. **If not**, check for `generated`, `v2`, or `models` directories at any depth **and** if the filename ends with `.py`:
   - If true, assign to `@example/sdk-tooling`.
4. **Default to `@example/core`** if none of the above conditions are met.

## Cautions
- Ensure condition evaluation order is strictly maintained (a > b > c > default).
- Verify filename extension matches `.py` for condition c.
- Do not assume `.py` files always map to `@example/sdk-tooling` unless in `generated`, `models`, or `v2` contexts.
- `sdk/tests/` paths with `payments` override other conditions.

Current observations and environment feedback always override this skill.