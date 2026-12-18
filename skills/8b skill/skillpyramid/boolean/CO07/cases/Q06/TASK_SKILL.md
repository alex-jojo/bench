# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file paths into team ownership categories based on directory structure and filename patterns.

## Possible Strategies
1. Parse the file path into directory components and filename
2. Check for payments directory (sdk/src/payments/ or sdk/tests/payments/)
3. Check for tests prefix (sdk/tests/)
4. Check for tooling directories (generated/v2/models at any depth)
5. Default to quality team if no other conditions apply

## Retrieved Lessons
- Paths under `sdk/src/payments/` or `sdk/tests/payments/` are owned by `@example/payments`
- Paths starting with `sdk/tests/` are owned by `@example/quality`
- Paths containing `generated`, `v2`, or `models` directories are owned by `@example/sdk-tooling`
- All other paths default to `@example/quality`

## Execution Checklist
- Split path into components: ["sdk", "src", "orders", "v1", "custom", "models", "dispatch.py"]
- Check if any component equals "payments" immediately after "sdk/src/" or "sdk/tests/": ❌
- Check if path starts with "sdk/tests/": ❌
- Check if any component equals "generated", "v2", or "models" (found "models"): ✅
- Apply team label: @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict order: payments > tests > tooling directories > default
- Filename suffixes (e.g., .py) only apply if all directory conditions fail
- Nested directories must be evaluated for all conditions

Current observations and environment feedback always override this skill.