# Determine Team for Test Files

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on structured path conditions.

## Possible Strategies
Evaluate the file path against conditions in order: a (payments directory), b (sdk/tests/ prefix), c (generated directory), d (v2 directory), e (models directory). The first matching condition determines the team; otherwise, default to @example/core.

## Retrieved Lessons
- **CO-co11-h05**: Test files in sdk/tests/ directory require checking for payments directory or test-specific conditions.
- **CO-co11-h19**: Path evaluation prioritizes sdk/tests/ prefix over other conditions.
- **CO-co11-h08**: Test files in sdk/tests/ directory are assigned to @example/payments by default.

## Execution Checklist
1. Check if path starts with `sdk/tests/` (condition b) → Team: @example/payments.
2. If not, check if directory contains `generated` (condition c) → Team: @example/sdk-tooling.
3. If not, check if directory contains `v2` (condition d) → Team: @example/core.
4. If not, check if directory contains `models` (condition e) → Team: @example/core.
5. Default: @example/core.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e).
- Avoid overriding condition b (sdk/tests/) with later conditions.
- Ensure filename ending in `.py` (condition f) is only checked if earlier conditions fail.

Current observations and environment feedback always override this skill.