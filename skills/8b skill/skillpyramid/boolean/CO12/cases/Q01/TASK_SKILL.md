# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in an SDK repository using directory structure and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models components.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check for `generated`, `v2`, or `models` directories **and** .py files (conditions c/d/e + f) → @example/core
4. Default to @example/sdk-tooling

## Retrieved Lessons
- Prioritize payments directories (sdk/src/payments/ or sdk/tests/payments/) for @example/payments
- Tests paths (sdk/tests/...) default to @example/quality
- Generated/v2/models components with .py files map to @example/core
- All other cases default to @example/sdk-tooling

## Execution Checklist
- Split path into components and identify matching conditions
- Check for payments directory first (highest priority)
- Verify if path starts with `sdk/tests/` for quality team
- Look for `generated`, `v2`, or `models` directories at any depth
- Confirm .py extension for core team mapping
- Default to sdk-tooling if no conditions match

## Cautions
- Payments directories take priority over tests paths
- Generated/v2/models patterns can appear at any depth in the path
- .py extension is only relevant for core team mapping
- Avoid assuming file content or business logic

Current observations and environment feedback always override this skill.