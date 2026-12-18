# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in the SDK repository by evaluating directory structure and filename patterns against prioritized conditions.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (payments team)
2. Check if path starts with `sdk/tests/` but not `sdk/tests/payments/` (quality team)
3. Check for directories named `generated`, `v2`, or `models` at any depth (sdk-tooling team)
4. Default to `@example/core` if none of the above conditions match

## Retrieved Lessons
- Use hierarchical directory analysis with priority ordering for condition evaluation
- Apply a → b → (c/d/e) condition sequence with depth-agnostic directory checks
- .ts files bypass .py-specific checks but still follow the same condition priority

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- Check if path starts with `sdk/tests/` but not `sdk/tests/payments/` → if yes, select @example/quality
- Check if any directory component is `generated`, `v2`, or `models` → if yes, select @example/sdk-tooling
- If none of the above conditions match, select @example/core

## Cautions
- Default rule applies only when all conditions fail
- Directory component matching is depth-agnostic for c/d/e
- .ts files follow same condition priority as .py files
- Paths under `sdk/tests/payments/` always map to @example/payments regardless of deeper directories

Current observations and environment feedback always override this skill.