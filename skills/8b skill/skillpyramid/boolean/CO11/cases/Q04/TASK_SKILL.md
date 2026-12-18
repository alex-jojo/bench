# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Split the file path into components using `/` as the delimiter.
2. Check condition a: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
3. Check condition b: If the path starts with `sdk/tests/` and no earlier condition matched, assign to `@example/quality`.
4. Check conditions c/d/e: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
5. Default: If none of the above conditions apply, assign to `@example/core`.

## Retrieved Lessons
- **team-ownership-rules**: Conditions are evaluated in strict order (a → b → c/d/e → default). Filenames are irrelevant unless part of conditions c/d/e. The presence of `models` in any directory component (e.g., `sdk/src/orders/v1/custom/models/`) triggers `@example/sdk-tooling`.

## Execution Checklist
- Split the path into components: `sdk`, `src`, `orders`, `v1`, `custom`, `models`, `dispatch.py`
- Check condition a: Path does not start with `sdk/src/payments/` or `sdk/tests/payments/` → **False**
- Check condition b: Path does not start with `sdk/tests/` → **False**
- Check conditions c/d/e: Directory component `models` exists → **True**
- Assign team: `@example/sdk-tooling`

## Cautions
- Conditions must be evaluated in strict order. For example, `models` in a subdirectory (e.g., `sdk/src/payments/v2/models/`) still triggers `@example/sdk-tooling` even if `payments` is present.
- Ensure no overlapping conditions exist. Paths with multiple matches (e.g., `generated/models.py`) follow the first matching rule in order.
- Filename extensions (e.g., `.py`) are irrelevant unless part of conditions c/d/e.

Current observations and environment feedback always override this skill.