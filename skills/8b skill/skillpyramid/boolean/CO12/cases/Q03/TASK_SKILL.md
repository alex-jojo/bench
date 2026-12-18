# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files for @example/core.

## Possible Strategies
1. Split the file path into components and identify the filename
2. Check conditions in priority order:
   - If path starts with `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
   - If path starts with `sdk/tests/` → @example/quality
   - If path contains `generated`, `v2`, or `models` directories **and** filename ends with `.py` → @example/core
   - Default to @example/sdk-tooling if none match

## Retrieved Lessons
- Priority order: payments directories > tests paths > generated/v2/models + .py files > default
- Conditions must be evaluated in exact order
- Do not assume file content or business logic

## Execution Checklist
- Split path into components: sdk/src/orders/v2/custom/codecs/dispatch_codec.py → [sdk, src, orders, v2, custom, codecs, dispatch_codec.py]
- Check condition a: directory after sdk/src is "orders" (not "payments") → false
- Check condition b: path does not start with sdk/tests/ → false
- Check condition c/d/e: path contains "v2" directory and filename ends with ".py" → true
- Map to @example/core based on condition c/d/e + f

## Cautions
- Conditions must be evaluated in exact order
- Default to @example/sdk-tooling only if no conditions match
- Verify directory components at any depth for generated/v2/models patterns
Current observations and environment feedback always override this skill.