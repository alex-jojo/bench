# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) using prioritized directory structure analysis.

## Possible Strategies
1. **Hierarchical Evaluation**: Check for `payments` directories immediately after `sdk/src/` or `sdk/tests/` (highest priority).
2. **Test Path Check**: If path starts with `sdk/tests/`, assign to `@example/core` (second priority).
3. **Generated/Models Check**: If any `generated`, `v2`, or `models` directories exist at any depth, assign to `@example/sdk-tooling` (third priority).
4. **Default Assignment**: If none match, default to `@example/quality`.

## Retrieved Lessons
- **CO-co05-h18**: Generated/models/.py files are evaluated via hierarchical path rules, with `payments` overriding them.
- **CO-co05-h08**: Dispatch.py files in generated/models directories require hierarchical evaluation.
- **CO-co05-h13**: `generated`/`models` directories map to `@example/sdk-tooling` when no higher-priority conditions are met.

## Execution Checklist
1. **Parse Path**: Split path into components: `sdk/src/orders/v1/generated/models/dispatch.py` → `['sdk', 'src', 'orders', 'v1', 'generated', 'models', 'dispatch.py']`.
2. **Check Condition a**: Is the directory immediately after `sdk/src/` exactly `payments`? No → `orders` is present.
3. **Check Condition b**: Does the path start with `sdk/tests/`? No → starts with `sdk/src/`.
4. **Check Condition c/d/e**: Are there any `generated`, `v2`, or `models` directories at any depth? Yes → `generated` and `models` are present.
5. **Apply First Matching Rule**: Assign to `@example/sdk-tooling` as per condition c/d/e.

## Cautions
- Strictly follow evaluation order: `payments` > `sdk/tests/` > `generated`/`models` > default.
- Default to `@example/quality` only when all conditions fail.
- Avoid assuming directory depth relationships not explicitly stated in rules.

Current observations and environment feedback always override this skill.