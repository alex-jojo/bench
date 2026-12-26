# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the `sdk` directory using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e) with filename checks, prioritizing payments directory placement and test suite context.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchy evaluation for payments > test suite > generated/v2/models > core.
- **sdk-path-team-mapping**: Abstract pattern for determining team ownership based on path conditions.
- **path-to-team-mapping**: Ordered evaluation of path conditions for team assignment.
- **CO-co05-h05**: Generated/v2/models directories override test suite and payments conditions.
- **CO-co05-h16**: `sdk/tests/` paths with `generated`/`models` map to `@example/quality` unless `.py` files map to `@example/sdk-tooling`.
- **CO-co05-h07**: `v2` and `models` directories override `payments` module for `@example/sdk-tooling`.

## Execution Checklist
1. **Check for Payments Module (a)**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
   - Example: `sdk/tests/payments/...` → `@example/payments`.

2. **Check for Test Suite (b)**:
   - If the path starts with `sdk/tests/` **but not under `payments`**, assign to `@example/quality`.
   - Example: `sdk/tests/orders/...` → `@example/quality`.

3. **Check for Generated/v2/Models (c/d/e)**:
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If filename ends with `.py`, assign to `@example/sdk-tooling`.
     - Otherwise, assign to `@example/core`.
   - Example: `sdk/tests/payments/v2/...` → `@example/sdk-tooling`.

4. **Default to Core**:
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Ensure condition evaluation order (a > b > c/d/e) is strictly followed.
- Avoid conflating test files (`.test.ts`) with Python files (`.py`).
- Handle edge cases where multiple conditions could apply (e.g., `v2` in `payments` directory overrides to `@example/sdk-tooling`).
- Generated/v2/models directories override test suite and payments conditions if present.

Current observations and environment feedback always override this skill.