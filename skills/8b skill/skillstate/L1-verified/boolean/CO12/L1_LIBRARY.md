# L1 Skill Library

## CO12-001

The revised skill prioritizes conditions in the order of **a** (payments directory), **b** (tests root), **c/d/e** (generated/v2/models), and defaults to **@example/core**. This ensures paths with explicit business logic (payments) or test roots (tests) override tooling rules.

**Target Label**: @example/payments (when a is satisfied)\
**Condition**:\
If the path contains `payments` as the directory immediately after `sdk/src/` or `sdk/tests/`, the team is `@example/payments`.\
If the path starts with `sdk/tests/`, the team is `@example/quality`.\
If any directory component is `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`.\
Otherwise, default to `@example/core`.\

**Predicted Correctness**:\
For paths matching **a**, the label is correct. For paths matching **b**, the label is correct. For paths matching **c/d/e**, the label is correct only if **a** or **b** are not satisfied. Otherwise, defaults to `@example/core`.\

This rule resolves counterexamples by explicitly prioritizing business logic (payments) and test roots (tests) over tooling keywords. Uncertainty remains for paths that do not match any of these conditions.

## CO12-002

The revised skill is: **If the path contains `generated` (condition c), the correct team is `@example/core`. If the path is in the `payments` directory (condition a) and does not contain `generated`, the correct team is `@example/payments`. If the path contains `v2` (condition d) or `models` (condition e), the correct team is `@example/quality`. For all other cases, the correct team is `@example/quality`.**\

**Target label:** `@example/payments`\
**Condition:** The path must satisfy both condition a (directory is `payments`) **and** not satisfy condition c (no `generated` directory), **and** not satisfy condition d (no `v2`) **and** not satisfy condition e (no `models`).\
**Predicted correctness:** True for paths in `sdk/src/payments/` or `sdk/tests/payments/` without `generated`, `v2`, or `models`; False otherwise.\

**Uncertainty:**\
- Paths in `sdk/src/payments/` or `sdk/tests/payments/` with `v2` or `models` (e.g., `sdk/src/payments/v2/models/refund.ts`) are excluded from `@example/payments`, but their correct team may depend on unobserved rules (e.g., `@example/quality` or `@example/sdk-tooling`).\
- Paths in `sdk/tests/` outside `payments` (e.g., `sdk/tests/orders/v1/models/test_dispatch.py`) default to `@example/quality`, but this may not cover all edge cases (e.g., `sdk/src/` with `v2` or `models`).\
- The presence of `v2` or `models` in non-payments directories (e.g., `sdk/src/orders/v2/models/dispatch.ts`) could further refine team assignments but lacks explicit conditions in the current rule.\

This rule aligns with cross_feedback examples (e.g., `sdk/tests/payments/v2/generated/models/refund.test.ts` is correctly labeled as `@example/core`) and in_bucket records (e.g., `sdk/tests/payments/v1/custom/models/refund.test.ts` is correctly labeled as `@example/payments`). The uncertainty stems from unobserved cases involving `v2`, `models`, or other directory components not explicitly addressed in the conditions.

## CO12-003

**Target Label:** `@example/core`\
**Condition:**\
1. If the path contains `generated` (condition c), the team is `@example/core`.\
2. If the path has `payments` immediately after `sdk/src/` or `sdk/tests/` (condition a), the team is `@example/payments`.\
3. If the path starts with `sdk/tests/` (condition b), the team is `@example/sdk-tooling`.\
4. Default: `@example/quality`.\

**Predicted Correctness:**\
- Paths with `generated` (e.g., `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`) are assigned `@example/core`.\
- Paths in `sdk/src/payments/` (condition a) are assigned `@example/payments`.\
- Paths in `sdk/tests/` (e.g., `sdk/tests/payments/v2/refund.test.ts`) are assigned `@example/sdk-tooling`.\
- All other paths default to `@example/quality`.\

**Uncertainty:**\
Paths with nested `generated` (e.g., `sdk/tests/payments/v2/generated/models/refund.test.ts`) or ambiguous directory structures (e.g., `custom` directories) may conflict between conditions. The presence of `v2` or `models` does not explicitly override conditions but may influence team assignment in unaccounted scenarios.\

**Revised Skill:**\
The skill now prioritizes `generated` (c) over `sdk/tests/` (b) and `payments` (a) to resolve conflicts. However, the cross_feedback indicates that paths with `payments` and additional subdirectories (e.g., `v2`, `custom`) may still be misclassified as `@example/quality`, suggesting ambiguity in the `payments` condition. The order of conditions ensures `generated` takes precedence, but edge cases involving nested directories remain unresolved.

## CO12-004

The reusable skill is to determine the team based on the path's structure, prioritizing conditions in the following order:\
1. **If the path starts with `sdk/tests/` (condition b)**, assign to `@example/quality`.\
2. **Else if the directory immediately after `sdk/src/` is `payments` (condition a)**, assign to `@example/payments`.\
3. **Else if the path contains any of `generated`, `v2`, or `models` directories (conditions c/d/e) AND the filename ends with `.py` (condition f)**, assign to `@example/sdk-tooling`.\
4. **Otherwise, default to `@example/core`**.\

This rule ensures that paths in test directories (`sdk/tests/`) are assigned to quality, payment-specific code to payments, Python files in generated/v2/models directories to tooling, and all other cases to core. The incorrect submission of `@example/sdk-tooling` for non-Python files (like `.ts`) highlights the necessity of checking condition f explicitly.

## CO12-005

The skill is to label a file as `@example/core` if the path contains the directory `generated` (fact c). This aligns with the observed cases where all three paths included `generated` in their directory structure, and the correct label was `@example/core`. The condition is triggered by the presence of `generated` at any depth in the path, overriding other potential conditions.

**Testable Condition**:\
If the path contains a directory component named `generated` (fact c), then the label is `@example/core`. This rule prioritizes `generated` directories, ensuring files in such paths are assigned to the core team regardless of other factors.

**Rejection**:\
This rule excludes `@example/payments`, `@example/quality`, and `@example/sdk-tooling` for paths with `generated`, as the presence of `generated` directly maps to the core team.

## CO12-006

The reusable skill is to assign the team `@example/payments` when the path begins with `sdk/tests/payments/` or `sdk/src/payments/`, regardless of deeper subdirectories. This prioritizes paths directly under the `payments` directory in `sdk/tests` or `sdk/src`, ensuring alignment with the team owning core payment-related code and tests.

**Testable Condition**:\
If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, then the team is `@example/payments`.\
This rule excludes other teams like `@example/quality` or `@example/sdk-tooling` for paths in the `payments` module, even if they include nested directories like `v2`, `generated`, or `codecs`.

## CO12-007

The skill is: **If the path is in the `payments` directory (a) and the filename ends with `.py` (f), or the directory contains `v2` (d) or `models` (e), then the team is `@example/quality`**. This condition aligns with the observations where both paths met these criteria, leading to the correct label. The presence of `v1` or `v2` (d) and `models` (e) in the directory, combined with the `payments` directory (a), triggers the quality team's ownership. The `.py` extension (f) further reinforces this classification.

**Testable Condition:**\
`a AND (d OR e OR f)` → `@example/quality`\
This rule excludes the default team (`@example/core`) and prioritizes quality for paths in `payments` with versioning (`v2`), model-related directories (`models`), or Python files (`.py`).

## CO12-008

The target label is **@example/sdk-tooling**, and the condition is:\
**If the path is in a module (like `payments`) in the `src` or `tests` directories (condition a), assign the corresponding team. Otherwise, if the path is in the `tests` directory (b), or contains `generated`, `v2`, `models`, or has a `.py` filename (c/d/e/f), assign `@example/sdk-tooling`.**\

**Predicted correctness**:\
- **True** for paths in `tests` (b) or with `generated`, `v2`, `models`, or `.py` (c/d/e/f) **unless** they belong to a specific module (e.g., `payments`) or other team (e.g., `core`, `quality`).\
- **False** for paths in `tests` that belong to other teams (e.g., `@example/core` or `@example/payments`).\

**Uncertainty**:\
- The rule does not explicitly account for module-specific teams (e.g., `@example/payments`) or other teams like `@example/core`/`@example/quality` beyond the `tests` directory. Paths in `tests` may require additional checks (e.g., filename patterns like `test_`, `test`, or specific modules) to avoid mislabeling.\

This revised rule prioritizes module-specific teams (a) over `tests` (b) and avoids overgeneralizing `tests` as `sdk-tooling` by excluding paths that belong to other teams.
