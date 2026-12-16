# L1 Skill Library

## CO05-001

The target label is **@example/quality**, but the original rule is insufficient. The correct condition must prioritize **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) over **b** (path starts with `sdk/tests/`). Paths in `sdk/tests/payments/` (a) are **@example/payments**, while other `sdk/tests/` paths (not a) are **@example/quality**. However, some `sdk/tests/` paths (e.g., `orders/`) are assigned to **@example/core** or **@example/sdk-tooling** due to additional factors like `generated` directories (c) or `codecs` (unspecified). The revised rule is:

**If the path starts with `sdk/tests/` and the directory immediately after is `payments` (a), the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`.**

This resolves the in_bucket cases (all `sdk/tests/payments/` paths correctly map to `@example/payments`) and aligns with cross_feedback where `sdk/tests/payments/` paths were misclassified as `@example/quality` (counterexamples). Remaining uncertainty exists for paths in `sdk/tests/` with other directories (e.g., `orders/`) or `generated` subdirectories.

## CO05-002

The reusable skill is to prioritize the presence of directories `generated`, `v2`, or `models` in the path over the `payments` directory. If any of these directories exist at any depth, the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/`, the team is `@example/quality`. The default is `@example/core` if none of these conditions apply.

**Testable Condition:**\
If the path contains any directory named `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`. This overrides the `payments` directory check. Otherwise, evaluate the remaining conditions in order.\

**Rejection Rule:**\
The label `@example/payments` is rejected when the path includes `generated`, `v2`, or `models` directories, as these indicate tooling-related files rather than core payment logic.

## CO05-003

The target label is **@example/sdk-tooling**. The revised condition prioritizes the presence of the `payments` directory immediately after `sdk/src/` or `sdk/tests/` (rule a) for **@example/payments**, then checks for paths containing `generated`, `v2`, or `models` at any depth (rules c, d, e) to assign **@example/core**, and defaults to **@example/sdk-tooling** for all other paths. This aligns with cross_feedback examples where paths under `sdk/tests/` (even without `payments`) often map to **@example/core** or **@example/sdk-tooling**, not **@example/quality**.

**Condition**:\
1. If the path satisfies rule a (payments directory immediately after `sdk/src/` or `sdk/tests/`), assign **@example/payments**.\
2. Else, if the path contains `generated`, `v2`, or `models` at any depth, assign **@example/core**.\
3. Else, default to **@example/sdk-tooling**.\

**Predicted correctness**:\
The revised condition aligns with observed labels in cross_feedback (e.g., `sdk/tests/orders/v2/generated/models/...` maps to **@example/core**) and avoids assigning **@example/quality** to paths starting with `sdk/tests/`. However, uncertainty remains for paths with ambiguous directory structures (e.g., `sdk/src/payments/v2/...`) or filenames ending in `.py` (rule f), which may require further refinement.

## CO05-004

The target label is **@example/sdk-tooling**, and the condition is:\
**If any directory component is `generated`, `v2`, or `models` (c/d/e), and the path does not start with `sdk/tests/payments/` (a) or `sdk/tests/` (b), then assign to `@example/sdk-tooling`.**\

**Predicted correctness:**\
- **True** for paths with `generated`, `v2`, or `models` that do not match `a` or `b`.\
- **False** for paths matching `a` (e.g., `sdk/src/payments/...`) or `b` (e.g., `sdk/tests/...`).\

**Uncertainty:**\
- The rule does not explicitly handle paths under `sdk/tests/` without `generated`, `v2`, or `models` (e.g., `sdk/tests/orders/...`) due to conflicting feedback. These cases remain unobserved.\

**Revised skill:**\
The team is determined by:\
1. **`a`** (path starts with `sdk/tests/payments/` or `sdk/src/payments/`) → `@example/payments`.\
2. **`b`** (path starts with `sdk/tests/`) → `@example/quality`.\
3. **`c/d/e`** (any directory component is `generated`, `v2`, or `models`) → `@example/sdk-tooling`.\
4. **Default** → `@example/core`.\

However, the feedback indicates that `c/d/e` is applied even when `a` or `b` could override it, leading to misclassification. The correct rule must prioritize `a` and `b` over `c/d/e`.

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

The revised skill prioritizes the `payments` directory (`a`) over other conditions, assigns `@example/sdk-tooling` only when `generated`, `v2`, or `models` directories are explicitly nested within `sdk/src/payments/` or `sdk/tests/payments/`, and defaults to `@example/core` for non-test paths.

**Target Label:** `@example/sdk-tooling`\
**Condition:**\
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and contains a directory named `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, assign `@example/quality`. For all other paths, default to `@example/core`.\

**Predicted Correctness:**\
- **In-bucket examples** (paths with `payments/` and nested `generated/v2/models`) are correctly labeled as `@example/sdk-tooling`.\
- **Cross-feedback counterexamples** (e.g., `sdk/src/payments/v1/generated/models/refund.py`) are excluded from `@example/sdk-tooling` due to the `payments/` directory being the top-level context.\
- **Test paths** (e.g., `sdk/tests/orders/v2/generated/...`) default to `@example/quality` or `@example/core` based on filename extensions or other context.\

**Uncertainty:**\
Paths with `generated/v2/models` outside `payments/` directories (e.g., `sdk/src/orders/v2/generated/...`) remain ambiguous without further rules.
