# L1 Skill Library

## CO10-001

The revised skill prioritizes paths in `sdk/tests/` over paths containing `generated`, `v2`, or `models`, resolving conflicts where test directories require quality ownership. It maintains distinct rules for `payments` directories and defaults to core for all other paths.\

**Target Label:** `@example/sdk-tooling`\
**Condition:**\
1. If the path starts with `sdk/tests/`, assign `@example/quality`.\
2. Else, if the path contains `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`.\
3. Else, if the path is in `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.\
4. Else, assign `@example/core`.\

**Predicted Correctness:**\
The revised rule correctly assigns `@example/quality` to test directories (e.g., `sdk/tests/payments/v2/custom/models/test_refund.py`) and `@example/sdk-tooling` to paths with `generated`, `v2`, or `models` in non-test contexts (e.g., `sdk/src/orders/v1/generated/models/dispatch.py`). However, ambiguity remains for paths in `sdk/src/payments/` or `sdk/tests/payments/` without these keywords, as their correct team is unresolved. The rule resolves conflicts with test directories but may misclassify paths in non-test directories with `generated`, `v2`, or `models` if additional context (e.g., business logic) is required.

## CO10-002

The target label is **@example/sdk-tooling**, determined by the presence of the `generated` directory (condition **c**). This rule prioritizes `generated` directories over other conditions, as they consistently map to this team in cross-feedback examples.

**Revised Condition:**\
1. If the path contains `generated` (condition **c**), the team is `@example/sdk-tooling`.\
2. Else if the path starts with `sdk/src/` or `sdk/tests/` and the next directory is `payments` (condition **a**), the team is `@example/payments`.\
3. Else, default to `@example/core`.\

**Predicted Correctness:**\
- Assigns `@example/sdk-tooling` to paths with standalone `generated` directories (e.g., `sdk/src/payments/v2/generated/models/refund.py`).\
- Assigns `@example/payments` to paths matching condition **a** (e.g., `sdk/src/payments/v2/custom/models/refund.py`).\
- Defaults to `@example/core` for paths not matching **a** or **c** (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`).\

**Uncertainty:**\
Paths with `generated` in ambiguous contexts (e.g., `generated/models` vs. `generated/other`) or nested within `models`/`v2` subdirectories remain unresolved. The correct team for such paths depends on additional context not captured by the current rules.

## CO10-003

The skill is to determine the team based on the path's structure. If the path is in a `payments` directory (immediately after `sdk/src/` or `sdk/tests/`), assign to `@example/payments`. If the path starts with `sdk/tests/`, assign to `@example/quality`. If the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`. Otherwise, default to `@example/core`. This prioritizes `payments` over `tests` and `generated`/`v2`/`models` over `tests`, ensuring consistency across paths.

## CO10-004

The correct team is not `@example/sdk-tooling` if the path starts with `sdk/tests` (condition b) or contains a directory named `generated` (condition c). This rule explains why all three submitted labels were incorrect: each path triggered either condition b or c, ruling out `@example/sdk-tooling`.

**Skill:**\
If the path satisfies **condition b** (starts with `sdk/tests`) or **condition c** (contains `generated`), then the team is not `@example/sdk-tooling`.\

This testable condition aligns with the observed cases, where the submitted label was incorrect due to these conditions being true.

## CO10-005

The skill is to assign the team `@example/core` if the path contains a directory named `generated`, and no earlier conditions (like `payments` or `tests`) are met. This is derived from the example where the path `sdk/src/orders/v1/generated/models/dispatch.ts` triggered the `generated` condition, leading to the correct label `@example/core`. The rule prioritizes conditions in order, ensuring `generated` only applies when higher-priority conditions (e.g., `payments`, `tests`) are not satisfied.

**Testable Condition:**\
If the path contains a directory named `generated` (condition `c`) and does not start with `sdk/tests/` (condition `b`) or have a directory named `payments` immediately after `sdk/src/`/`sdk/tests/` (condition `a`), then assign `@example/core`. Otherwise, evaluate subsequent conditions or default to `@example/sdk-tooling`.

## CO10-006

The revised skill prioritizes the presence of `generated` (c) or `models` (e) directories over `v2` (d) or `payments` (a) directories. Paths in `generated` or `models` directories are assigned to `@example/quality` or `@example/sdk-tooling`, respectively. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (a), the team is `@example/payments`. Otherwise, the default team is `@example/core`.

**Target Label**: `@example/payments`\
**Condition**:\
1. If the path contains `generated` (c) at any depth, assign to `@example/sdk-tooling`.\
2. If the path contains `models` (e) at any depth, assign to `@example/quality`.\
3. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (a), assign to `@example/payments`.\
4. Default to `@example/core`.\

**Predicted Correctness**: True for paths in `payments` directories without `generated`/`models`, false otherwise.\

**Uncertainty**: The exact team for paths with `v2` (d) or nested `models` (e) remains ambiguous without explicit rules for these cases.

## CO10-007

The revised skill prioritizes filenames ending in `.py` (condition f) over test paths (condition b). If a file in `sdk/tests/` has a `.py` extension, it belongs to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/`, it belongs to `@example/quality`. This addresses counterexamples where `.py` files in test directories were misclassified. The condition remains uncertain for non-`.py` test files not covered by other rules.\

**Target Label**: `@example/sdk-tooling`\
**Condition**: If the filename ends with `.py` (condition f), the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/` (condition b), the team is `@example/quality`.\
**Predicted Correctness**: True for `.py` files in `sdk/tests/`, false for non-`.py` test files not matching other conditions.

## CO10-008

The reusable skill is to determine the team based on the presence of the directory `payments` immediately following `sdk/src/` or `sdk/tests/` in the file path. If this condition is met, the team is **@example/sdk-tooling**. This rule aligns with the observed correct labels for all four paths, as they all contain `payments` in the directory structure. Other conditions (e.g., `generated`, `v2`, or `sdk/tests/`) are secondary and do not override this primary rule.

**Testable Condition:**\
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (fact **a**), then the team is **@example/sdk-tooling**. This rule prioritizes paths under `payments` in the SDK source or test directories, assigning them to the SDK tooling team.
