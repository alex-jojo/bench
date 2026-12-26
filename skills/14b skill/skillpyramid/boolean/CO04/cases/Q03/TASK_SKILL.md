# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label to a file path based on CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership using CODEOWNERS policy.

## Retrieved Lessons
- **CO-co04-h03**: If the path starts with `sdk/tests/`, assign to `@example/quality` (confirmed by trajectory H03).
- **CO-co04-h08**: Paths starting with `sdk/tests/` should be assigned to `@example/quality` (contradicts earlier suggestions for `@example/sdk-tooling`).
- **CO-co04-h17**: If none of a or b apply, and any of c, d, e are present, assign to `@example/sdk-tooling`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If **true**, assign to `@example/payments`.
   - If **false**, proceed.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If **true**, assign to `@example/quality` (based on H03 and H08).
   - If **false**, proceed.

3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - If **true**, assign to `@example/sdk-tooling` (based on H17).
   - If **false**, proceed.

4. **Default**: Assign to `@example/core`.

## Cautions
- Ensure evaluation follows strict condition order (a → b → c/d/e → default).
- Conflicting guidance exists for `sdk/tests/` paths (some suggest `@example/sdk-tooling` if `.py` file, others `@example/quality`). Prioritize `@example/quality` based on confirmed trajectories (H03, H08).
- Handle nested directory structures correctly (e.g., `sdk/tests/orders/v1/generated/...` still starts with `sdk/tests/`).

Current observations and environment feedback always override this skill.