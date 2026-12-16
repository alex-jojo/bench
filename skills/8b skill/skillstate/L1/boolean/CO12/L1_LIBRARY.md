# L1 Skill Library

## CO12-001

The skill is: If any directory component in the path is `generated`, `v2`, or `models`, the file belongs to the `@example/sdk-tooling` team. This rule overrides other conditions and ensures generated code, versioned modules, or model-related files are consistently routed to the tooling team. The incorrect submission of `@example/core` in the example highlights the need to prioritize this condition over default assumptions.

**Testable condition**:\
If the path contains `generated`, `v2`, or `models` (at any depth), the correct team is `@example/sdk-tooling`. This rule explicitly excludes `@example/core` for such paths.

## CO12-002

The skill is: **If the path starts with `sdk/tests/` (condition b), the correct team is not `@example/payments`.**

This rule aligns with the observed data where all four paths were incorrectly labeled as `@example/payments`. The first and fourth paths begin with `sdk/tests/`, suggesting the correct team should be `@example/quality` (or another team not payments). The third path, though containing `payments` in its directory (condition a), was also mislabeled, implying condition a may not map to payments. The second path, lacking any of the three conditions, defaults to a non-payments team. Thus, the rejection of `@example/payments` for paths starting with `sdk/tests/` is a consistent pattern.

**Testable condition**: If the submitted label is `@example/payments` and the path starts with `sdk/tests/`, then the correct label is not `@example/payments`.

## CO12-003

The reusable skill is to determine the team based on whether the path starts with `sdk/tests/` (condition b). If this is true, the team is `@example/sdk-tooling`. The incorrect submission of `@example/quality` for the path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` confirms that condition b maps to `@example/sdk-tooling`, not `@example/quality`. This rule is validated by the observation where the path satisfies condition b and the correct team is not `@example/quality`.

**Skill:** If the path starts with `sdk/tests/`, the team is `@example/sdk-tooling`.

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

The skill is to assign the label `@example/sdk-tooling` when the path is in the `tests` directory (`b`), contains `v2`, `models`, or `generated` directories (`c`, `d`, or `e`), or has a `.py` filename (`f`). This covers the example cases where the submitted label was correct, as the paths either met `b` (tests), `d` (v2), `e` (models), or `f` (filename). The condition prioritizes `b` and `c/d/e` over `f` to ensure tooling-related files (tests, versioning, models) are grouped, while `.py` files fall back to the default if no other conditions apply.

**Skill:**\
If `b` (path starts with `sdk/tests/`) is true, or `c` (contains `generated`), `d` (contains `v2`), or `e` (contains `models`) is true, or `f` (filename ends with `.py`) is true, then assign `@example/sdk-tooling`. This rule aligns with the example's correct submissions, where paths in `tests`, `v2`, `models`, or with `.py` files were correctly labeled as `@example/sdk-tooling`.
