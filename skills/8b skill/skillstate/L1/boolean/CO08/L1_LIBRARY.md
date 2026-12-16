# L1 Skill Library

## CO08-001

The skill is to determine the team based on the path's structure. If the path starts with `sdk/tests/payments/` (condition a), assign to `@example/payments`. If it starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b), assign to `@example/quality`. If any directory component is `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`. This rule correctly identifies the team by prioritizing condition a for payments-related tests, condition b for general tests, and condition c/d/e for tooling-generated files. The incorrect submission of `@example/core` was ruled out by these conditions.

## CO08-002

The team is **@example/quality** if the path starts with `sdk/tests/` and the filename ends with `.py` (conditions **b** and **f**). Otherwise, the team is determined by other rules. The submitted label **@example/quality** is incorrect for the given paths because none of them satisfy **b AND f** (the only condition mapping to quality). The correct teams for these paths are **@example/payments** (for paths in `sdk/tests/payments/`) or **@example/sdk-tooling** (for paths containing `generated`, `v2`, or `models` in their directory structure). The skill rejects **@example/quality** when the path does not meet **b AND f**.

**Testable Condition**:\
If the submitted label is **@example/quality**, it is incorrect unless the path satisfies **b AND f** (starts with `sdk/tests/` and ends with `.py`). Otherwise, the label is invalid.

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

The reusable skill is: **If the path contains a directory named 'generated', 'v2', or 'models', the file belongs to the @example/sdk-tooling team.**

This rule aligns with the observed examples where paths like `generated/codecs/` (c) and `models/` (e) were correctly labeled as @example/sdk-tooling. The conditions (c, d, or e) override earlier checks (a, b) and default to this team when met, ensuring consistency for generated code, versioned modules, and model definitions.
