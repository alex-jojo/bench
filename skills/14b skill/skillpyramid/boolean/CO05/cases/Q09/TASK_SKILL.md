# Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four allowed team labels based on hierarchical directory structure and filename patterns.

## Possible Strategies
1. Evaluate path components against ordered conditions (a, b, and a third condition involving generated/v2/models) to determine the team, using the first matching condition.
2. Use the `hierarchical-path-evaluation` skill for prioritized condition checking when paths start with `sdk/src/payments/` or `sdk/tests/payments/`.

## Retrieved Lessons
- **CO-co05-h04**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` trigger hierarchical evaluation and map to `@example/payments`.
- **CO-co05-h17**: Payments-specific paths use hierarchical evaluation for team assignment, ensuring `@example/payments` is selected regardless of nested directories.
- **CO-co05-h18**: Files in `sdk/src`/`sdk/tests` with `generated`, `v2`, or `models` directories and `.py` files use hierarchical logic but are overridden by payments directory conditions.

## Execution Checklist
1. **Split path into components**: Identify the filename and directory structure.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check condition b**: If the path starts with `sdk/tests/` but does not meet condition a, proceed to the third condition.
4. **Check third condition**: If any directory component is `generated`, `v2`, or `models` at any depth AND the filename ends with `.py`, assign based on hierarchical evaluation (typically `@example/sdk-tooling`).
5. **Default assignment**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure condition evaluation order is strictly enforced: **a → b → third condition**.
- The default label should only be used when all conditions fail.
- Verify that directory depth checks for `generated`, `v2`, and `models` are applied at any level, not just immediate parents.
- Do not assume test file attributes (like `.test.ts`) override payments directory rules.

Current observations and environment feedback always override this skill.