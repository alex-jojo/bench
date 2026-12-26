# determine-file-ownership-by-path-rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on file path structure using prioritized directory and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if the directory after `sdk/tests/` is exactly `payments` (condition a).
3. Check for `models` directory (condition e).
4. Check for `v2` directory (condition d).
5. Check if the filename ends with `.py` (condition f).
6. Use default team if none apply.

## Retrieved Lessons
- Paths in `sdk/tests/payments/` map to `@example/payments` (CO-co06-h01).
- `models` directories under `sdk/tests/` map to `@example/core` (CO-co06-h20).
- `sdk/tests/` paths not under `payments/` map to `@example/quality` (CO-co06-h04).

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b): Yes.
- Check if directory after `sdk/tests/` is `payments` (condition a): Yes.
- Use condition a: Team is `@example/payments`.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- `payments` directories under `sdk/tests/` override other conditions.
- Ensure no conflicting rules apply when multiple conditions are met.
Current observations and environment feedback always override this skill.