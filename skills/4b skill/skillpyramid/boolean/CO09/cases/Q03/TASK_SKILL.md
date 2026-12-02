# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/payments`.
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign to `@example/payments`.
3. If not, check for any directory component that is `generated` (condition c), `v2` (condition d), or `models` (condition e). These override all except `sdk/tests/`.
4. If not, check if the filename ends with `.py` (condition f). If true, assign to `@example/core`.
5. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co09-h18**: Files in `sdk/tests/payments/` are explicitly assigned to `@example/payments`.
- **CO-co09-h07**: Prioritizes `sdk/tests/` paths over other conditions.
- **path-based-team-assignment**: Enforces strict condition order (b > a > c > d > e > f).

## Execution Checklist
- **Check if path starts with `sdk/tests/`**: Yes → Assign to `@example/payments`.
- **Else, check for `payments` directory**: Not applicable here (path starts with `sdk/tests/`).
- **Check for `generated`, `v2`, or `models` directories**: Present (`generated`), but condition b already applies.
- **Check filename extension**: `.test.ts` → Not `.py`, so condition f does not apply.
- **Default**: Only used if all conditions fail.

## Cautions
- Conditions must be evaluated in strict order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all except `sdk/tests/`.
- The file path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies condition b (starts with `sdk/tests/`) and is explicitly mapped to `@example/payments` by CO-co09-h18.
- Environment feedback always overrides this skill.

Current observations and environment feedback always override this skill.