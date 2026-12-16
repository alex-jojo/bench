# L1 Skill Library

## CO02-001

The reusable skill is to determine the correct team by evaluating the path against the following priority rules:\
1. **@example/payments** if the path starts with `sdk/src/payments/` (condition a).\
2. **@example/quality** if the path starts with `sdk/tests/` (condition b).\
3. **@example/sdk-tooling** if any directory component is `generated`, `v2`, or `models` (conditions c/d/e).\
4. **@example/core** as a default if none of the above apply.\

The incorrect submission of `@example/core` was rejected because the paths met higher-priority conditions (e.g., `sdk/src/payments/`, `sdk/tests/`, or `generated`/`models` directories). This highlights that the default label should only apply when no other conditions are satisfied.

## CO02-002

If the path contains any directory named `generated`, `v2`, or `models` (regardless of depth), the team is `@example/sdk-tooling`. This rule overrides the default `@example/payments` for paths in `sdk/src/payments` or `sdk/tests/payments` when such directories exist.

**Testable Condition**:\
When any of the directories `generated`, `v2`, or `models` appear in the path (at any depth), the team is `@example/sdk-tooling`. This explains why the submitted label `@example/payments` was incorrect for all three paths.

**Skill**:\
Paths with `generated`, `v2`, or `models` directories (at any depth) belong to `@example/sdk-tooling`, overriding the default team assignment for `sdk/src/payments` or `sdk/tests/payments`.

## CO02-003

The submitted label `@example/sdk-tooling` is incorrect for all three observations. The correct team is determined by the first true condition among **a** (payments directory), **b** (tests directory), or **c** (generated directory), with a default of **core**. The label `@example/sdk-tooling` is only valid when **c** is true and **a**/**b** are false. In the given cases, **a** or **b** override **c**, making `@example/sdk-tooling` incorrect.

**Skill:**\
If the path satisfies **a** (payments directory) or **b** (tests directory), the team is **@example/payments** or **@example/quality**, respectively. If **c** (generated directory) is true and **a**/**b** are false, the team is **@example/sdk-tooling**. Otherwise, default to **@example/core**. The label `@example/sdk-tooling` is invalid unless **c** is the first true condition.

## CO02-004

The correct label for the observation is determined by the filename ending with `.py` (fact **f**), which maps to the default label **@example/core**. This suggests that when **f** is true, the label is assigned regardless of other conditions. The path satisfies **a**, **d**, and **e**, but the presence of **f** overrides earlier conditions, indicating that **f** is the decisive factor in this case.

**Skill:** If the filename ends with `.py` (fact **f**), assign the label **@example/core**. This rule prioritizes **f** as the determining condition, overriding other potential matches like **a**, **d**, or **e**.

## CO02-005

The team owns files in `sdk/src/` or `sdk/tests/` that contain directories named `payments`, `v2`, or `models` at any depth. This rule prioritizes `payments` directories first, then `v2`, then `models`, ensuring consistent ownership for core SDK components, versioned modules, and model definitions.

**Skill:** If the path is in `sdk/src/` or `sdk/tests/` and contains a directory named `payments`, `v2`, or `models` (in that priority order), assign `@example/payments`.

This rule aligns with the observed patterns where all correct labels for the provided paths matched this condition, excluding unrelated directories like `generated`. The default would apply to paths not meeting these criteria, such as `generated/` or non-versioned, non-model files.

## CO02-006

The skill is to assign files located in the `sdk/tests/` directory (condition b) to the `@example/quality` team. This rule consistently matches the provided observations where all paths begin with `sdk/tests/` and the correct label is `@example/quality`.

**Testable Condition:**\
If the path starts with `sdk/tests/`, then the team is `@example/quality`.\
This rule overrides other conditions (e.g., `generated`, `v2`, or `models` directories) because condition b is evaluated first. Counterexamples (e.g., `sdk/tests/generated/...`) still fall under this rule, as the `sdk/tests/` prefix takes precedence.
