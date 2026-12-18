# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path contains `generated`, `v2`, or `models` directories (conditions c/d/e) → @example/sdk-tooling
3. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
4. Default to @example/core if none of the above conditions are met

## Retrieved Lessons
- **Condition a priority**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` are consistently labeled `@example/payments` (CO-co03-h04, CO-co03-h08).
- **Generated/v2/models override**: Paths containing `generated`, `v2`, or `models` directories map to `@example/sdk-tooling` unless condition a is satisfied (sdk-team-ownership).
- **Test file exceptions**: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a (CO-co03-h04).
- **Condition order**: Conditions must be evaluated in strict order (a → b → c/d/e → default) to avoid conflicts (CO-co03-h02).

## Execution Checklist
1. **Check condition a**: Is the path under `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes → `@example/payments` (skip remaining checks)
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → `@example/quality` (skip remaining checks)
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` directories?  
   - If yes → `@example/sdk-tooling` (skip remaining checks)
4. **Default**: If none of the above → `@example/core`

## Cautions
- **Condition conflicts**: `v2` directories may override other conditions in some cases (CO-co03-h02), but this is not universally confirmed.
- **Filename extensions**: Ignore `.ts`, `.py`, or other extensions for ownership determination.
- **Ambiguity**: The mapping of `v2` and `models` to `@example/sdk-tooling` is based on observed patterns, not explicit rules.

Current observations and environment feedback always override this skill.