# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team label for a file path using a prioritized hierarchy of conditions based on directory structure and filename patterns.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (Condition a) → assign to `@example/payments`.
2. If the path starts with `sdk/tests/` (Condition b) and contains `generated`, `v2`, or `models` (Conditions c/d/e) **and** the filename ends with `.py` (Condition f) → assign to `@example/sdk-tooling`.
3. If any directory component is `generated`, `v2`, or `models` (Conditions c/d/e) without a `.py` extension → assign to `@example/core`.
4. Default to `@example/quality` if none of the above conditions are met.

## Retrieved Lessons
- **CO-co11-h08**: Priority-based logic for `payments` directory patterns.
- **CO-co11-h16**: Special handling for `sdk/tests/` paths, with fallback to `@example/quality`.
- **priority-based-path-to-team-mapping**: Strict hierarchical evaluation of path components, ensuring `@example/payments` takes precedence over other conditions.

## Execution Checklist
1. **Check Condition a**: Split the path on `/`. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` and stop.
2. **Check Condition b**: If the path starts with `sdk/tests/`, proceed to evaluate:
   - **Check Conditions c/d/e and f**: If any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py`, assign to `@example/sdk-tooling`.
3. **Check Conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (regardless of filename extension), assign to `@example/core`.
4. **Default**: If none of the above conditions are met, assign to `@example/quality`.

## Cautions
- Filenames ending in `.ts` (like `dispatch.test.ts`) do not satisfy Condition f (`.py`), so they may fall into `@example/core` if `generated`, `v2`, or `models` are present.
- Nested directories may trigger multiple condition checks, but higher-priority conditions (like `a`) override lower ones.
- The default team (`@example/quality`) should only be used when no other conditions apply, and this may require further validation depending on the repository's policies.

Current observations and environment feedback always override this skill.