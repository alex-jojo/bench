# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in an SDK repository by analyzing path components against priority rules for payments directories, tests paths, and generated/v2/models markers.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. If not, check for test path prefix (`sdk/tests/`)
3. If not, detect generated/v2/models directories with .py files
4. Default to sdk-tooling if no patterns match

## Retrieved Lessons
- Payments directories (sdk/src/payments/ or sdk/tests/payments/) always override other patterns
- Generated/v2/models markers only apply when payments directory is not present
- .ts files are handled similarly to .py files for ownership rules
- The order of evaluation is critical: payments > tests > generated/v2/models > default

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check for presence of `generated`, `v2`, or `models` directories **and** filename ends with .py → if yes, select @example/core
- If none of the above, select @example/sdk-tooling

## Cautions
- Never assume file content or business logic
- Generated directories do not override payments directories when both are present
- .ts files follow the same ownership rules as .py files
- Maintain strict evaluation order for non-conflicting cases

Current observations and environment feedback always override this skill.