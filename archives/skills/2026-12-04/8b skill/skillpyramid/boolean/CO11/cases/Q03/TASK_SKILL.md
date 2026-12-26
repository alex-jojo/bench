# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path structure using prioritized conditions and a default rule.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a) → assign `@example/payments`.
2. Check if the path starts with `sdk/tests/` (condition b) → assign `@example/quality`.
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) → assign `@example/sdk-tooling`.
4. If none of the above, default to `@example/core` if the filename ends with `.py` (condition f).

## Retrieved Lessons
- **CO-co11-h14**: Paths starting with `sdk/src/payments/` always map to `@example/payments`, overriding other conditions.
- **CO-co11-h09**: Paths starting with `sdk/tests/` map to `@example/sdk-tooling`, not `@example/quality`.
- **CO-co11-h18**: Presence of `generated`, `v2`, or `models` directories maps to `@example/sdk-tooling`.
- **CO-co11-h17**: Paths with `v2` or `models` may map to `@example/core`, but this is resolved by prioritizing condition checks.

## Execution Checklist
1. **Parse the path**: Split into components and identify the filename.
2. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If **yes**, assign `@example/payments`.
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign `@example/quality`.
4. **Check conditions c/d/e**: Does any directory component match `generated`, `v2`, or `models`?
   - If **yes**, assign `@example/sdk-tooling`.
5. **Default to f**: If none of the above, check if the filename ends with `.py` → assign `@example/core`.

## Cautions
- Conditions are evaluated in order; earlier conditions override later ones.
- Avoid assuming filename extensions (e.g., `.py`) influence ownership unless explicitly stated.
- Verify that directory components like `generated`, `v2`, or `models` are evaluated at any depth, not just immediate parents.
- If conflicting feedback arises (e.g., `v2`/`models` mapping to both `@example/sdk-tooling` and `@example/core`), prioritize the first true condition in the evaluation order.

Current observations and environment feedback always override this skill.