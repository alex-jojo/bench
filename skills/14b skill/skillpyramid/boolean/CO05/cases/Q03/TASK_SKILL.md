# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership labels (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) using hierarchical path evaluation rules.

## Possible Strategies
1. **Check for payments directory**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately.
2. **Check for test paths with models**: If the path starts with `sdk/tests/` and contains `models` at any depth, use hierarchical evaluation to determine if it overrides to `@example/payments` or defaults to `@example/quality`.
3. **Fallback to default**: If none of the above, use the default team based on file type or directory structure.

## Retrieved Lessons
- **CO-co05-h04**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments` regardless of deeper directories like `models` or `generated`.
- **CO-co05-h19**: Test paths with `models` directories are evaluated hierarchically, but `payments` directories override this rule.
- **CO-co05-h18**: Files in `sdk/src`/`sdk/tests` with `generated`, `v2`, or `models` directories are evaluated by prioritized path analysis, but `payments` takes precedence.

## Execution Checklist
1. **Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`**:
   - If true, assign `@example/payments` immediately.
   - Ignore deeper directories like `models`, `v1`, or `custom`.
2. **If not, check for `sdk/tests/` and presence of `models` at any depth**:
   - Use hierarchical evaluation to determine if this path maps to `@example/quality` or another team.
3. **If none of the above conditions are met**, use the default team based on file type or directory structure (e.g., `@example/core` for generic files).

## Cautions
- **Strict evaluation order**: Always prioritize `payments` directories (`a`) over `models`/`generated` (`e`/`c`) or test paths (`b`).
- **Do not assume `.ts` files are handled by the same rules as `.py` files**.
- **Avoid overriding shared evaluation logic**: Rely on the hierarchical-path-evaluation framework's prioritization rules (payments > generated/v2/models > test paths > default).

Current observations and environment feedback always override this skill.