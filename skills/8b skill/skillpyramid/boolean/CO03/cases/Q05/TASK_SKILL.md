# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e) → @example/sdk-tooling
4. If not, default to @example/core

## Retrieved Lessons
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` always map to @example/payments (condition a)
- Test files in `sdk/tests/payments/` directories belong to @example/payments even with subdirectories
- The presence of `v2` directories (condition d) can override condition a in some cases, but this path does not contain `v2`

## Execution Checklist
- Split the path into components: `sdk`, `tests`, `payments`, `v1`, `custom`, `codecs`, `refund_codec.test.ts`
- Verify condition a: directory immediately after `sdk/tests/` is `payments` ✅
- Check condition b: path starts with `sdk/tests/` (already satisfied by condition a) ❌
- Check conditions c/d/e: no `generated`, `v2`, or `models` directories found ❌
- Apply condition a mapping: @example/payments ✅

## Cautions
- Prioritize condition a for paths in `sdk/src/payments/` or `sdk/tests/payments/`
- Avoid assuming test-related teams (@example/quality) for `src` directories
- The presence of `v2` directories (condition d) can override condition a in some cases, but this path does not contain `v2`

Current observations and environment feedback always override this skill.