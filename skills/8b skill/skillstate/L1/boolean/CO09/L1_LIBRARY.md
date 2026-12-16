# L1 Skill Library

## CO09-001

The correct skill is to prioritize the presence of `sdk/tests/` paths for the quality team, `generated` directories for the SDK tooling team, and `payments` directories for the payments team, with the core team as the default.

**Testable Condition:**\
If the path starts with `sdk/tests/`, assign to `@example/quality`.\
Otherwise, if any directory component is `generated`, assign to `@example/sdk-tooling`.\
Otherwise, if the directory immediately after `sdk/src/` is `payments`, assign to `@example/payments`.\
Else, default to `@example/core`.\

This rule aligns with the observed cases where paths in `sdk/tests/` (quality) and `generated` directories (tooling) were mislabeled as core, while the default core label is only used for paths that do not match any of the prioritized conditions.

## CO09-002

The skill is to determine the team based on the path's structure, prioritizing test files over other categories. If the path starts with `sdk/tests/` (rule b), it belongs to the quality team. For other paths, if the directory contains `models` (rule e) or `v2` (rule d), it is assigned to the core team. This rule correctly excludes the payments team for the observed cases.

**Testable Condition**:\
If the path starts with `sdk/tests/` (rule b), the team is `@example/quality`. Otherwise, if the directory contains `models` (rule e) or `v2` (rule d), the team is `@example/core`.\

This rule aligns with the observed feedback, where submissions to `@example/payments` were incorrect, and test files (rule b) are explicitly mapped to quality.

## CO09-003

The reusable skill is: **If the path contains a directory named `generated`, the team is `@example/sdk-tooling`**. This rule aligns with the observation that both paths in the example include the `generated` directory, yet the submitted label `@example/quality` was incorrect. The presence of `generated` directories (condition c) overrides other conditions (like `sdk/tests/` or `payments/`), assigning the file to the SDK tooling team, which handles generated code. This rule is testable by checking for the existence of `generated` in the path hierarchy, ensuring consistency across files in such directories.

## CO09-004

The team is determined by checking if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If so, the team is `@example/payments`. If not, check if the path starts with `sdk/tests/` (team `@example/quality`). If neither, check for the presence of `generated`, `v2`, or `models` in any directory (team `@example/sdk-tooling`). If none of these conditions apply, default to `@example/core`.

**Skill:**\
If the path begins with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. Otherwise, if it starts with `sdk/tests/`, assign to `@example/quality`. If any directory in the path is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`. Default to `@example/core` if none of these conditions are met.

**Testable Condition:**\
The team is `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. This condition overrides other rules due to its priority in the evaluation order.

## CO09-005

The skill is to assign the label **@example/core** when the path starts with `sdk/tests/` or contains directories named `generated`, `v2`, or `models`. Otherwise, if the directory is `payments` or the filename ends with `.py`, assign **@example/payments**. If none of these conditions are met, default to **@example/quality**. This rule aligns with the observed cases where both paths triggered the core team due to `sdk/tests/` and `v2/models` directories, respectively.

## CO09-006

The reusable skill is to determine ownership by checking if the path begins with `sdk/src/payments/` or `sdk/tests/payments/`. This matches condition **a**, which identifies the immediate directory after `sdk/src/` or `sdk/tests/` as `payments`, directly mapping to the `@example/payments` team. All provided examples satisfy this rule, confirming its validity.

**Testable Condition**:\
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.\
This rule prioritizes condition **a** over others (like **b** or **c**) and aligns with the observed correct labels in the input.

## CO09-007

The reusable skill is: **If the path starts with `sdk/tests/` (condition b), then the team is `@example/quality`**. This rule aligns with the two observed cases where paths under `sdk/tests/` (e.g., `sdk/tests/orders/v2/generated/models/dispatch.test.ts`) were correctly labeled as `@example/quality`. The rule prioritizes condition b over other conditions (a, c, d, e, f) and explicitly maps `sdk/tests/`-prefix paths to the quality team, resolving ambiguity in the provided trajectories.

## CO09-008

The skill is to assign the label `@example/sdk-tooling` when the file path contains a directory named `generated`. This rule aligns with both observations, where the presence of `generated` in the path (e.g., `sdk/src/orders/v1/generated/` and `sdk/tests/orders/v2/generated/`) overrides other conditions, ensuring the correct team ownership.

**Testable Condition**:\
If the path contains a directory component exactly named `generated` (fact `c`), then the label is `@example/sdk-tooling`. This rule prioritizes `c` over other conditions, ensuring consistency with the observed correct labels.

**Rejection**:\
This rule excludes `@example/quality` and `@example/payments` for paths with `generated`, even if other conditions (like `b` or `a`) are true. The default `@example/core` applies only if none of the conditions (including `c`) are met.
