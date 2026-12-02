# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on priority conditions about directory structure and filename patterns.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path starts with `sdk/tests/payments/` or `sdk/src/payments/` (payments directory)
3. If not, check if the path starts with `sdk/tests/` (quality team)
4. If not, check for any directory component being `generated`, `v2`, or `models` (sdk-tooling team)
5. If none match, default to core team

## Retrieved Lessons
- Use hierarchical priority order: payments directory > tests prefix > generated/v2/models directories > default
- Filename extensions like `.py` only matter for the default rule
- Overlapping conditions (like `sdk/tests/payments/`) are resolved by priority order

## Execution Checklist
- Split the path into components: ["sdk", "src", "orders", "v2", "generated", "models", "dispatch.py"]
- Check if any component is "payments" immediately after "sdk/src/" or "sdk/tests/": No
- Check if path starts with "sdk/tests/": No
- Check for "generated", "v2", or "models" in any directory component: Yes (v2, generated, models)
- Assign team: @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict priority order
- Filename extensions only apply to the default rule
- Ensure directory components are checked at any depth in the path

Current observations and environment feedback always override this skill.