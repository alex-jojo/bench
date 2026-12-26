# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the `sdk` directory using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path conditions in the following order:
1. Check if the path matches condition a (payments module)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories (conditions c/d/e)
4. Default to core team if none apply

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchical evaluation of path conditions (a > b > c/d/e)
- **CO-co05-h16**: File ownership assignment based on path components (e.g., `generated`/`models` in tests → quality)
- **CO-co05-h05**: Presence of `v2` or `generated` in path overrides `payments` module mapping
- **CO-co05-h07**: `v2` in path overrides `payments` module and assigns to `@example/sdk-tooling` if filename ends with `.py`

## Execution Checklist
1. **Check for `payments` module**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.

2. **Check for test suite**:
   - If the path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`.

3. **Check for `generated`, `v2`, or `models` directories**:
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If filename ends with `.py`, assign to `@example/sdk-tooling`.
     - Otherwise, assign to `@example/core`.

4. **Default fallback**:
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Ensure strict evaluation order: a > b > c/d/e
- Default to core only when all conditions fail
- Avoid filename content analysis, focus solely on directory structure
- Presence of `v2` or `generated` in path may override `payments` module mapping
- `.py` files with `generated`/`models` directories map to `@example/sdk-tooling`

Current observations and environment feedback always override this skill.