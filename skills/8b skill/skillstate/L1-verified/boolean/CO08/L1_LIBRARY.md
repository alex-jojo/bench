# L1 Skill Library

## CO08-001

The skill is to determine the team based on the path's structure. If the path starts with `sdk/tests/payments/` (condition a), assign to `@example/payments`. If it starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b), assign to `@example/quality`. If any directory component is `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`. This rule correctly identifies the team by prioritizing condition a for payments-related tests, condition b for general tests, and condition c/d/e for tooling-generated files. The incorrect submission of `@example/core` was ruled out by these conditions.

## CO08-002

The revised skill prioritizes conditions for **@example/payments** first, then **@example/core**, followed by **@example/sdk-tooling**, and finally **@example/quality**.

**Target Label**: @example/payments (when the path matches condition a), @example/core (when the path is in `sdk/tests/` and contains `generated`, `v2`, or `models`), @example/sdk-tooling (when the path is in `sdk/src/` and contains `generated`, `v2`, or `models`), or @example/quality (when the path starts with `sdk/tests/` and ends with `.py`).

**Condition**:\
If the path is in `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign to **@example/payments**.\
Else, if the path is in `sdk/tests/` and contains `generated`, `v2`, or `models` (conditions **b, c, d, or e**), assign to **@example/core**.\
Else, if the path is in `sdk/src/` and contains `generated`, `v2`, or `models` (conditions **c, d, or e**), assign to **@example/sdk-tooling**.\
Else, if the path starts with `sdk/tests/` and ends with `.py` (conditions **b and f**), assign to **@example/quality**.\
Otherwise, default to **@example/quality**.\

**Predicted Correctness**:\
The revised rule correctly identifies the team for the majority of cases, including paths in `sdk/tests/payments/` (mapped to **@example/payments**), paths with `generated`, `v2`, or `models` in `sdk/tests/` (mapped to **@example/core**), and paths with `generated`, `v2`, or `models` in `sdk/src/` (mapped to **@example/sdk-tooling**). The **@example/quality** label is only valid when the path meets **b and f** and is not covered by earlier conditions.\

**Uncertainty**:\
Paths in `sdk/src/` without `generated`, `v2`, or `models` and not in `sdk/src/payments/` may default to **@example/quality**, but this requires further validation.

## CO08-003

The correct team is not `@example/sdk-tooling` when the path satisfies **any** of the following conditions:\
- **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`)\
- **b** (path starts with `sdk/tests/`)\
- **c** (contains `generated` in any directory)\
- **d** (contains `v2` in any directory)\
- **e** (contains `models` in any directory).\

This rule rejects the `@example/sdk-tooling` label for paths that fall into these categories, as observed in the three cases where the submitted label was incorrect. The skill identifies that `@example/sdk-tooling` is only valid when none of these conditions apply.

## CO08-004

The skill is to assign the label `@example/core` when the path satisfies condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`). This rule aligns with the observation where the path `sdk/tests/payments/v2/generated/models/test_refund.py` correctly maps to `@example/core`. The condition prioritizes `a` over other rules, ensuring payments-related files are routed to the core team.

**Testable Condition**:\
If condition **a** is true (i.e., the path starts with `sdk/tests/payments/` or `sdk/src/payments/`), then the label is `@example/core`. This rule excludes other labels for paths meeting **a**, even if other conditions (like `b`, `c`, `d`, or `e`) might also apply.

## CO08-005

The reusable skill is to assign the label `@example/payments` if the file path meets **any** of the following conditions:\
1. **Starts with `sdk/tests/`** (rule `b`),\
2. **Contains a directory named `payments` immediately after `sdk/src/` or `sdk/tests/`** (rule `a`),\
3. **Includes a directory named `generated`, `v2`, or `models`** at any depth (rules `c`, `d`, or `e`).\

This rule prioritizes the first true condition in the order of evaluation and ensures all observed cases (including paths in `sdk/src/`, `sdk/tests/`, and nested directories) are consistently labeled `@example/payments`.\

**Testable Condition**:\
If **any of the conditions `b`, `a`, `c`, `d`, or `e`** is true, then the submitted label is `@example/payments`. This excludes only the label `@example/core` (default) when none of these conditions apply.

## CO08-006

The reusable skill determines ownership based on the presence of specific directory structures or path patterns. If the path is within `sdk/src/payments/` (a) or starts with `sdk/tests/` (b), the team is **@example/quality**. If the path contains `generated`, `v2`, or `models` directories (c/d/e), the team is **@example/sdk-tooling**. Otherwise, the default is **@example/payments**. This rule aligns with the observed correct labels for paths in the `payments` directory and files with `.py` extensions, prioritizing quality ownership for payment-related code.

**Testable Condition:**\
If the path is in `sdk/src/payments/` (a) or starts with `sdk/tests/` (b), the team is **@example/quality**. If any directory component is `generated`, `v2`, or `models` (c/d/e), the team is **@example/sdk-tooling**. Otherwise, default to **@example/payments**.

## CO08-007

The revised skill prioritizes team determination based on the directory structure before considering generated/v2/models directories.

**Target Label:** @example/payments\
**Condition:** If the path starts with `sdk/src/payments/` (a) or `sdk/tests/payments/` (b), the file belongs to @example/payments. If the path starts with `sdk/tests/` (b) but not `sdk/tests/payments/`, it belongs to @example/quality. If the path contains `generated`, `v2`, or `models` (c/d/e), it belongs to @example/sdk-tooling. Default to @example/core.\

**Predicted Correctness:**\
- **In-bucket records:** Correct (both paths with `generated`/`models` in `sdk/src/orders` and `sdk/src/orders` are labeled as @example/sdk-tooling).\
- **Cross-feedback records:**\
  - Paths in `sdk/tests/payments` (e.g., `sdk/tests/payments/v2/generated/models/`) are misclassified as @example/sdk-tooling but should be @example/core or @example/payments, indicating the rule needs further refinement.\
  - Paths in `sdk/src/payments` (e.g., `sdk/src/payments/v1/custom/models/refund.py`) are misclassified as @example/quality but should be @example/payments, highlighting the need to prioritize `sdk/src/payments` over other conditions.\

**Uncertainty:**\
- The exact team for paths in `sdk/tests/payments` (e.g., `sdk/tests/payments/v2/generated/models/`) remains ambiguous, as some are labeled @example/core and others @example/payments.\
- The rule does not account for filename-based team assignment (e.g., `.test.ts` files in `sdk/tests/payments` might belong to @example/quality).\

**Revised Rule:**\
If the path starts with `sdk/src/payments/` (a) or `sdk/tests/payments/` (b), assign to @example/payments. If the path starts with `sdk/tests/` (b) but not `sdk/tests/payments/`, assign to @example/quality. If the path contains `generated`, `v2`, or `models` (c/d/e), assign to @example/sdk-tooling. Default to @example/core.
