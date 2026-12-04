# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path based on CODEOWNERS policy by evaluating path components against ordered conditions.

## Possible Strategies
Evaluate path components in sequence: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path contains `generated`, `v2`, or `models` at any depth (override rule).
3. If not, check if the path starts with `sdk/tests/` (condition b).
4. If not, check for presence of `generated`, `v2`, `models` (conditions c-d-e) or `.py` filename (condition f).
5. Default to `@example/core` if no conditions match.

## Retrieved Lessons
- **CO-co03-h08**: Immediate `payments` directory evaluation for team assignment.
- **CO-co03-h05**: Override rule for paths containing `generated`, `v2`, or `models` at any depth, assigning to `@example/sdk-tooling`.
- **ordered-path-evaluation**: Sequential evaluation of conditions a → b → c → d → e → f for ownership determination.

## Execution Checklist
1. **Check for override conditions**:
   - If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling` immediately.
2. **Check condition a**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **Check condition b**:
   - If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **Check conditions c-d-e-f**:
   - If any of these are true (in order), assign to `@example/sdk-tooling`.
5. **Default**:
   - If none of the above apply, assign to `@example/core`.

## Cautions
- The override rule for `generated`, `v2`, or `models` takes precedence over earlier conditions.
- Ensure the evaluation order is strictly followed: override → a → b → c-d-e-f → default.
- Do not assume any condition overrides another unless explicitly stated in the rules.

Current observations and environment feedback always override this skill.