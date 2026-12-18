# Path-to-Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on structured path conditions and prioritization rules.

## Possible Strategies
1. Parse the file path into components
2. Check if the path matches the payments directory pattern (a)
3. If not, check if it matches test directory pattern (b)
4. If not, check for generated/v2/models directory components (c/d/e)
5. Default to core team for remaining paths

## Retrieved Lessons
- Apply conditions in strict order: payments directory (a) → test directory (b) → generated/v2/models (c/d/e) → default
- The filename's extension (e.g., .ts) is irrelevant unless part of conditions c/d/e
- Conditions must be evaluated sequentially with no overlaps

## Execution Checklist
- Split the path into components using `/` as delimiter
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If condition a is met, select `@example/payments`
- If not, check if the path starts with `sdk/tests/` (condition b)
- If condition b is met, select `@example/quality`
- If neither a nor b apply, check for any directory components being `generated`, `v2`, or `models` (conditions c/d/e)
- If any of c/d/e are found, select `@example/sdk-tooling`
- If none of the above conditions apply, select `@example/core`

## Cautions
- Conditions must be evaluated in the exact order specified
- Ensure the path is properly formatted with correct directory separators
- Test files in payments directory (like refund_codec.test.ts) still belong to payments team
- Avoid assuming filename patterns unless explicitly stated in conditions

Current observations and environment feedback always override this skill.