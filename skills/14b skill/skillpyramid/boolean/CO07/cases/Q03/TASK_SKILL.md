# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a monorepo using CODEOWNERS rules, prioritizing the payments module override, then test directory base, then generated/v2/models patterns with `.py` files.

## Possible Strategies
1. Check if the path matches the payments module override rule (`sdk/src/payments/` or `sdk/tests/payments/`)
2. If not, check if the path starts with `sdk/tests/`
3. If the path starts with `sdk/tests/`, check for `generated`, `v2`, or `models` directories and `.py` extension
4. If none apply, default to `@example/sdk-tooling` or `@example/core` based on context

## Retrieved Lessons
- **sdk-path-to-payments-team**: Unconditionally assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- **CO-co07-h06**: Assigns `@example/quality` for `sdk/tests/` paths not in the payments module
- **CO-co07-h08**: Maps `sdk/tests/` paths with `generated`, `v2`, or `models` directories to `@example/payments`

## Execution Checklist
1. Split the path on `/` and identify the filename
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a)
   - If true, assign `@example/payments`
3. If not, check if the path starts with `sdk/tests/` (Condition b)
   - If true, check for `generated`, `v2`, or `models` directories at any depth
   - If found, assign `@example/payments` (based on CO-co07-h08)
   - If not, assign `@example/quality` (based on CO-co07-h02)
4. If neither condition a nor b applies, check for `generated`, `v2`, or `models` directories and `.py` extension (Condition c)
   - If true, assign `@example/sdk-tooling` or `@example/core` based on context
5. If none of the above, default to `@example/core` or `@example/sdk-tooling`

## Cautions
- Must strictly follow condition evaluation order
- Default label is only used when all conditions fail
- Avoid assuming label mappings not explicitly defined in rules
- Conflicting rules (e.g., `generated` in `sdk/tests/` paths) require prioritization based on retrieved skills

Current observations and environment feedback always override this skill.