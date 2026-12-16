# L1 Skill Library

## CO01-001

The skill is to determine the team based on the path's structure by checking conditions in order:\
1. If the path is in `sdk/src/payments/` or `sdk/tests/payments/` (fact **a**), assign to `@example/payments`.\
2. If the path starts with `sdk/tests/` (fact **b**), assign to `@example/quality`.\
3. If any directory component is `generated`, `v2`, or `models` (facts **c/d/e**), assign to `@example/sdk-tooling`.\
4. If none of the above, default to `@example/core`.\

This prioritizes payment-related code, test files, and generated/tooling components, resolving ambiguity through hierarchical rules.

## CO01-002

The skill is to assign the team `@example/quality` when the path starts with `sdk/tests/`. This rule aligns with the observed incorrect submissions of `@example/payments` for paths like `sdk/tests/orders/v2/generated/models/dispatch.test.ts` and `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts`. The condition `b` (path starts with `sdk/tests`) consistently triggers this team, overriding other conditions due to its higher priority in the evaluation order. This rule excludes the submitted label `@example/payments` for such paths.

## CO01-003

The reusable skill is to prioritize the presence of a `generated` directory (fact **c**) over other conditions. If a path contains `generated` at any depth, the team is **@example/sdk-tooling**. Otherwise, if the path starts with `sdk/tests` (fact **b**), the team is **@example/quality**. If the path includes a `payments` directory (fact **a**), the team is **@example/payments**. The default is **@example/core**. This rule explains why the submitted label **@example/quality** was incorrect for both paths: the first path included `generated` (fact **c**), and the second path included `payments` (fact **a**), both overriding the default.

**Testable condition**: If the path contains `generated` (fact **c**), assign **@example/sdk-tooling**. If not, check for `sdk/tests` (fact **b**) or `payments` (fact **a**) in order. Reject **@example/quality** when `generated` or `payments` directories are present.

## CO01-004

The correct label is determined by evaluating the path against three ordered conditions:\
1. **If the path starts with `sdk/tests/` (condition b)**, assign `@example/quality`.\
2. **If the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)**, assign `@example/payments`.\
3. **If any directory component is `generated`, `v2`, `models`, or the filename ends with `.py` (condition c/d/e/f)**, assign `@example/core`.\
4. **Otherwise**, default to `@example/sdk-tooling`.\

The submitted label `@example/sdk-tooling` was incorrect because all three paths matched earlier conditions (b, a, or c/d/e/f), which override the default. The skill explicitly rejects `@example/sdk-tooling` when any of the prioritized conditions apply.

## CO01-005

The reusable skill is to assign the team `@example/core` when **none of the conditions a, b, or (c OR d OR e)** are met. This rule aligns with all observations where the correct label is `@example/core`, as no path in the dataset satisfies any of the specified conditions.

**Testable Condition:**\
If the path does not satisfy **a** (payments directory), **b** (tests root), or **(c OR d OR e)** (generated/v2/models directory), then the team is `@example/core`.\

This rule resolves all cases by defaulting to `@example/core` when no other conditions apply, ensuring consistency across the dataset.

## CO01-006

The reusable skill is: **If the path's directory immediately following `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), then the file belongs to the `@example/payments` team.**

This rule prioritizes condition a over other potential matches (like rule b for test files) due to its specific structural alignment with the `payments` module's directory hierarchy. It resolves ambiguity by focusing on the immediate parent directory of `sdk/src/` or `sdk/tests/`, ensuring consistency for both source and test files within the `payments` module.

## CO01-007

The reusable skill is: **If the file path starts with `sdk/tests/`, the team is `@example/quality`**.

This rule is derived from the observation that all three correct examples in the input share the prefix `sdk/tests/`, and the submitted label `@example/quality` was confirmed as correct. The conditions are evaluated in order, and since `b` (path starts with `sdk/tests/`) is the second condition, it takes precedence over other potential rules (like `a` or `c/d/e`). This ensures consistency for test files in the `sdk/tests/` directory, which are consistently assigned to the quality team.
