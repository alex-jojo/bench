# L1 Skill Library

## CO05-001

The reusable skill is: **If the path starts with `sdk/tests/`, the team is `@example/quality`**.

This rule aligns with all three observations where the submitted label `@example/core` was incorrect. The paths all match condition **b** (starting with `sdk/tests/`), which explicitly maps to the `@example/quality` team. The incorrect submission suggests that the observed label (`@example/core`) was wrongly applied, reinforcing that **test files in `sdk/tests/` belong to the quality team**.

Counterexamples would involve paths not starting with `sdk/tests/` (e.g., `sdk/src/payments/...`), which would fall under other rules (e.g., **a** for payments modules). This rule is testable and resolves the observed inconsistency.

## CO05-002

The reusable skill is to prioritize the presence of directories `generated`, `v2`, or `models` in the path over the `payments` directory. If any of these directories exist at any depth, the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/`, the team is `@example/quality`. The default is `@example/core` if none of these conditions apply.

**Testable Condition:**\
If the path contains any directory named `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`. This overrides the `payments` directory check. Otherwise, evaluate the remaining conditions in order.\

**Rejection Rule:**\
The label `@example/payments` is rejected when the path includes `generated`, `v2`, or `models` directories, as these indicate tooling-related files rather than core payment logic.

## CO05-003

The skill is to prioritize team ownership based on the directory structure. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (rule a), the team is **@example/payments**. If not, check if the path starts with `sdk/tests/` (rule b), assigning **@example/quality**. Otherwise, evaluate other conditions. The default is **@example/sdk-tooling**. This prioritizes payment-related modules over tests or tooling.

**Testable condition**:\
If the path satisfies rule a (payments directory immediately after `sdk/src/` or `sdk/tests/`), assign **@example/payments**. Otherwise, if it satisfies rule b (starts with `sdk/tests/`), assign **@example/quality**. Rejection of **@example/quality** in the observation indicates rule a takes precedence.

## CO05-004

The reusable skill is to determine the team based on the priority of conditions: **if the path starts with `sdk/tests/payments/` (a) → `@example/payments`**, **else if it starts with `sdk/tests/` (b) → `@example/quality`**, **else if any directory component is `generated`, `v2`, or `models` (c/d/e) → `@example/sdk-tooling`**, and **otherwise → `@example/core`**. The submitted label `@example/sdk-tooling` was incorrect in the examples because it failed to prioritize earlier conditions (e.g., `a` or `b`) that override the third condition. The skill must evaluate conditions in order, ensuring that `a` and `b` take precedence over `c/d/e`.

## CO05-005

The team is determined by checking if the path is in `sdk/src` or `sdk/tests` and does not contain the directory `payments`. If these conditions are met, the team is `@example/core`. This aligns with the examples, where all correct labels were `@example/core` for paths in `src` or `tests` but not in `payments`.

**Skill:**\
If the path starts with `sdk/src/` or `sdk/tests/` and does not contain the directory `payments` in its path, then the team is `@example/core`.

## CO05-006

The reusable skill is determined by checking if the path starts with `sdk/tests/` and contains a directory named `generated`. If both conditions are met, the team is `@example/payments`. This aligns with the observation where the path includes `sdk/tests/` and `generated/`, leading to the correct label.

**Testable Condition:**\
If the path starts with `sdk/tests/` (rule b) **and** contains a directory named `generated` (rule c), then the team is `@example/payments`. Otherwise, apply subsequent rules or default to `@example/quality` if rule b is true.

This condition resolves the observation by combining rule b and c, prioritizing `@example/payments` when both are satisfied.

## CO05-007

The correct team for paths starting with `sdk/tests/` is `@example/quality`. This rule is supported by the observation where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` was correctly labeled under `@example/quality`. The presence of `sdk/tests/` in the path (condition **b**) triggers this assignment, overriding other conditions like `generated` (condition **c**) due to the ordered evaluation.

**Skill:** If the path begins with `sdk/tests/`, the owning team is `@example/quality`. This rule applies regardless of other directory components (e.g., `generated`, `v1`, or `models`) because condition **b** is prioritized.

**Testable Condition:**\
If `path.startswith("sdk/tests/")` (condition **b**), then the team is `@example/quality`.\
**Rejection:** This rule excludes `@example/quality` only when condition **b** is false.

## CO05-008

The reusable skill is to assign the team `@example/sdk-tooling` if any directory component in the path is exactly `generated`, `v2`, or `models`. This rule overrides other conditions and ensures consistency for files in test suites, versioned directories, or model-related code.

**Testable Condition:**\
If the path contains any directory named `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`. This condition takes precedence over other rules like `a` (payments directory) or `b` (tests directory).

**Rationale:**\
The examples show that files in `v2/`, `generated/`, or `models/` directories are consistently assigned to `@example/sdk-tooling`, even when other conditions (e.g., `sdk/tests/payments/`) might apply. This prioritizes infrastructure, versioning, and model-related code under the tooling team.
