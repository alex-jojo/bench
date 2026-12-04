# Path-to-Team Mapping for CODEOWNERS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the `sdk/` directory using a strict priority hierarchy.

## Possible Strategies
Apply the priority-based path evaluation logic:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (highest priority).
2. If the path starts with `sdk/tests/`, check for presence of `generated`, `v2`, or `models` directories **and** `.py` extension (next priority).
3. If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/core`.
4. Default to `@example/quality` if none of the above apply.

## Retrieved Lessons
- **priority-based-path-to-team-mapping**: Use strict priority hierarchy: a > b > c/d/e > f.
- **CO-co11-h02**: Test-related paths with `generated`, `v2`, `models` and `.py` map to `@example/sdk-tooling`.
- **CO-co11-h10**: Validate `sdk/tests/` paths using shared priority logic, ensuring `@example/sdk-tooling` is prioritized for specific patterns.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes → assign `@example/payments` (highest priority).
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → proceed to check:
     - Are there any directory components `generated`, `v2`, or `models` **and** does the filename end with `.py`?
       - If yes → assign `@example/sdk-tooling`.
3. **Check conditions c/d/e**: Are there any directory components `generated`, `v2`, or `models` at any depth?
   - If yes → assign `@example/core`.
4. **Default**: Assign `@example/quality` if none of the above conditions are met.

## Cautions
- Do not assume `.py` files in `sdk/src/` paths map to `@example/sdk-tooling` unless condition b is explicitly met.
- Avoid using `@example/core` as a default for paths outside `sdk/` or without `generated`/`v2`/`models`.
- Higher-priority conditions must override lower ones (e.g., `payments` directory takes precedence over `sdk/tests/` checks).

Current observations and environment feedback always override this skill.