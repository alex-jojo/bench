# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team for a file path based on directory structure and prioritized conditions within the sdk directory.

## Possible Strategies
Evaluate the file path against conditions in order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). 
2. If not, check if the path starts with `sdk/tests/` (condition b). 
3. If neither, check for `generated`, `v2`, or `models` in any directory component (conditions c/d/e). 
4. If none apply, default to `@example/core`.

## Retrieved Lessons
- **payments-team-determination**: Assign `@example/payments` when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
- **CO-co05-h04**: Prioritize `payments` directory checks over `tests` or other components.
- **CO-co05-h06**: Delegate `sdk/tests/payments/` paths to the payments team determination skill.

## Execution Checklist
1. Split the path into components. The last component is `dispatch_codec.test.ts`.
2. Check if the path starts with `sdk/tests/` → **Yes** (`sdk/tests/orders/...`).
3. Since condition b is true, assign to `@example/quality` regardless of other components like `v2`.
4. No conflicting conditions override this decision.

## Cautions
- Conditions are evaluated in strict order: `a → b → c/d/e → default`.
- The presence of `v2` or other components does not override condition b if it is met.
- Always verify that the path starts with `sdk/tests/` before checking other conditions.
- The default team (`@example/core`) is only used when none of the specific conditions apply.

Current observations and environment feedback always override this skill.