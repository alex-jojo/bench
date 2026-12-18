# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership labels: @example/payments, @example/quality, @example/sdk-tooling, or @example/core based on directory structure and filename patterns.

## Possible Strategies
1. Check if path matches payments directory (sdk/src/payments/ or sdk/tests/payments/) → @example/payments
2. If not, check if path starts with sdk/tests/ → @example/quality
3. If not, check for generated/v2/models directories **and** filename ends with .py → @example/core
4. Default to @example/sdk-tooling for unclassified .py files

## Retrieved Lessons
- Prioritize payments directories (a) > tests paths (b) > generated/v2/models + .py (c/d/e + f) > default
- Maintain original order for non-conflicting cases
- Do not assume file content or business logic

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → label as @example/payments
- If not, check if path starts with `sdk/tests/` (condition b) → label as @example/quality
- If not, check if any directory component is `generated`, `v2`, or `models` **and** filename ends with `.py` (conditions c/d/e + f) → label as @example/core
- If none of the above, default to @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict priority order
- .py files default to @example/core unless classified by earlier conditions
- Do not infer ownership from file content or business logic

Current observations and environment feedback always override this skill.