# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign files to teams based on hierarchical path conditions with precedence rules, defaulting to @example/core when no conditions match.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. If not, check if path starts with `sdk/tests/` and contains `generated`, `models`, or `v2` directories
3. If not, check for `generated`, `models`, or `v2` directories at any depth with `.py` files
4. Default to @example/core if none match

## Retrieved Lessons
- From `hierarchical-path-team-assignment`: Payment module paths take precedence over other conditions. For non-payment paths, `sdk/tests/` with `generated`/`models`/`v2` directories map to quality/sdk-tooling based on file type.
- From `CO-co08-h02`: Paths containing `models` directory (at any depth) without `payments` or `sdk/tests/` prefix map to @example/sdk-tooling if file ends with `.py`.
- From `payments-module-generated-models-to-quality`: Non-Python files in payment modules with `generated`/`models`/`v2` directories map to @example/quality, but this does not apply to Python files.

## Execution Checklist
1. **Check for payments module**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign to `@example/payments`
2. **Check for test paths**: Does the path start with `sdk/tests/`?
   - If yes → Check for `generated`, `models`, or `v2` directories:
     - If found and file ends with `.py` → Assign to `@example/sdk-tooling`
     - If found and file does not end with `.py` → Assign to `@example/quality`
3. **Check for model directories**: Does the path contain `generated`, `models`, or `v2` at any depth?
   - If yes and file ends with `.py` → Assign to `@example/sdk-tooling`
4. **Default assignment**: If none of the above → Assign to `@example/core`

## Cautions
- Always evaluate conditions in strict order (payments > tests > model directories)
- Do not assume `models` directories always map to @example/sdk-tooling unless in non-test contexts
- File extension (.py) is critical for distinguishing between @example/sdk-tooling and @example/quality assignments
- `sdk/tests/` paths with `generated`/`models`/`v2` override other conditions

Current observations and environment feedback always override this skill.