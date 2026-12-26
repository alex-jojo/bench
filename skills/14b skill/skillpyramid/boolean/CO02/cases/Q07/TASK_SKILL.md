# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
CODEOWNERS_POLICY_EVALUATION: Determine the correct team label for a file path based on prioritized conditions and directory structure.

## Possible Strategies
Evaluate path components in strict priority order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If neither, check for presence of `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **path-to-team-mapping-logic**: Hierarchical evaluation of path components for team assignment with strict priority order (a > b > c/d/e)
- **CO-co02-h02**: Priority of path prefix evaluation for ownership (e.g., `sdk/src/payments/...` → `@example/payments`)
- **CO-co02-h03**: Importance of generated directory detection in test paths (`sdk/tests/.../generated/...` → `@example/payments`)
- **CO-co02-h11**: Test files with `generated`/`v2`/`models` directories map to `@example/quality` when condition a is false
- **CO-co02-h04**: Presence of `generated`/`v2`/`models` directories maps to `@example/sdk-tooling` when no higher conditions apply

## Execution Checklist
1. **Split path into components**:
   - `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` → `["sdk", "tests", "payments", "v1", "generated", "codecs", "refund_codec.test.ts"]`

2. **Check condition a**:
   - Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - Yes: `sdk/tests/payments/...` → `@example/payments` (overrides all other conditions)

3. **If condition a is false**:
   - Check condition b: Does the path start with `sdk/tests/`?
   - If yes, check for `generated`, `v2`, or `models` (conditions c/d/e)
   - If any found, assign `@example/quality` (CO-co02-h03, CO-co02-h11)
   - If none, default to `@example/core`

4. **If condition a is false and condition b is false**:
   - Check for `generated`, `v2`, or `models` at any depth
   - If found, assign `@example/sdk-tooling` (CO-co02-h04)
   - If none, default to `@example/core`

## Cautions
- Condition a takes precedence over all other conditions
- File extensions (e.g., `.ts`) do not override condition a
- `generated`/`v2`/`models` directories only apply when condition a is false
- Test files (`sdk/tests/...`) may map to `@example/quality` if they contain `generated`/`v2`/`models` (CO-co02-h03, CO-co02-h11)
- Default to `@example/core` only when no conditions match

Current observations and environment feedback always override this skill.