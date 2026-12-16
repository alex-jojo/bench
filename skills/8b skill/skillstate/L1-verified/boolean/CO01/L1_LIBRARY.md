# L1 Skill Library

## CO01-001

The skill is to determine the team based on the path's structure by checking conditions in order:\
1. If the path is in `sdk/src/payments/` or `sdk/tests/payments/` (fact **a**), assign to `@example/payments`.\
2. If the path starts with `sdk/tests/` (fact **b**), assign to `@example/quality`.\
3. If any directory component is `generated`, `v2`, or `models` (facts **c/d/e**), assign to `@example/sdk-tooling`.\
4. If none of the above, default to `@example/core`.\

This prioritizes payment-related code, test files, and generated/tooling components, resolving ambiguity through hierarchical rules.

## CO01-002

The revised skill assigns the team `@example/payments` when the path is under `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If the path starts with `sdk/tests/` but does not match condition a, it defaults to `@example/quality` (condition b). For other paths, it checks for `generated`, `v2`, or `models` directories (conditions c, d, e) or a `.py` filename (condition f) to assign to `@example/core`. If none of these apply, the default is `@example/core`.

**Condition**:\
If the path is under `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign to `@example/payments`.\
Else if the path starts with `sdk/tests/` (condition b), assign to `@example/quality`.\
Else if the path contains `generated`, `v2`, or `models` (conditions c, d, e) or ends with `.py` (condition f), assign to `@example/core`.\
Default to `@example/core`.\

**Predicted Correctness**:\
True for paths matching condition a (e.g., `sdk/tests/payments/v2/...`), false for paths under `sdk/tests/` but not payments (e.g., `sdk/tests/orders/...` unless they include `generated`, `models`, or `.py`). Counterexamples like `sdk/tests/orders/v1/generated/models/...` are correctly assigned to `@example/core`, while `sdk/tests/payments/v1/...` are correctly assigned to `@example/payments`. The rule remains uncertain for paths not matching any explicit conditions.

## CO01-003

The revised skill prioritizes the presence of a `payments` directory (fact **a**) over other conditions. If a path contains `payments` at any depth, the team is **@example/payments**. If not, check for a `generated` directory (fact **c**) in any depth for **@example/sdk-tooling**. If neither, check if the path starts with `sdk/tests` (fact **b**) for **@example/quality**. The default is **@example/core**.

**Target Label**: @example/payments\
**Condition**: If the path contains `payments` (fact **a**), assign **@example/payments**. If not, check for `generated` (fact **c**) in any depth for **@example/sdk-tooling**. If neither, check if the path starts with `sdk/tests` (fact **b**) for **@example/quality**.\
**Predicted Correctness**: True for paths with `payments`, false for paths with `generated` in `sdk/tests` (which should be assigned to **@example/sdk-tooling**), and false for other cases.\
**Uncertainty**: Paths with `generated` in `sdk/tests` may require further refinement to align with the correct team ownership.

## CO01-004

The revised skill prioritizes the `payments` directory and `sdk/tests/` prefix over core conditions to avoid incorrect assignments.

**Target label:** `@example/payments`\
**Condition:**\
1. If the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign `@example/payments`.\
2. If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.\
3. If any directory component is `generated`, `v2`, or `models`, or the filename ends with `.py` (conditions c/d/e/f), assign `@example/core`.\
4. Default to `@example/sdk-tooling`.\

**Predicted correctness:**\
- Correctly assigns `@example/payments` to paths in `sdk/src/payments/` or `sdk/tests/payments/` (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.py`).\
- Correctly assigns `@example/quality` to `sdk/tests/` paths not in `payments/` (e.g., `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`).\
- Correctly assigns `@example/core` to paths with `generated`, `v2`, `models`, or `.py` (e.g., `sdk/src/orders/v2/generated/models/dispatch.ts`).\
- Defaults to `@example/sdk-tooling` for unclassified paths.\

**Uncertainty:**\
- Overlapping cases (e.g., `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`) may require explicit prioritization of `payments` over `tests`.\
- Nested directories with `generated`, `v2`, or `models` in non-core contexts (e.g., `sdk/src/payments/v2/generated/models/`) remain ambiguous.\

**Revised rule:** The payments and tests conditions now take precedence over core conditions to resolve conflicts in cross-feedback examples.

## CO01-005

The revised skill assigns the team based on priority conditions, mapping each condition to its corresponding label. The target label is **@example/core**, but this is only used when none of the other conditions apply.

**Condition:**\
If the path satisfies **a** (payments directory), assign **@example/payments**.\
Else if the path satisfies **b** (tests root), assign **@example/quality**.\
Else if any directory component is **c** (generated), **d** (v2), or **e** (models), assign **@example/sdk-tooling**.\
Else, assign **@example/core**.\

**Predicted Correctness:**\
The rule resolves all cases by prioritizing conditions in order. For the in_bucket examples, the correct labels align with this logic. Counterexamples (e.g., paths in `sdk/tests/` being labeled as quality) confirm the mapping. The original skill’s default to core was incorrect because it ignored condition-specific team assignments.

## CO01-006

The reusable skill is: **If the path's directory immediately following `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), then the file belongs to the `@example/payments` team.**

This rule prioritizes condition a over other potential matches (like rule b for test files) due to its specific structural alignment with the `payments` module's directory hierarchy. It resolves ambiguity by focusing on the immediate parent directory of `sdk/src/` or `sdk/tests/`, ensuring consistency for both source and test files within the `payments` module.

## CO01-007

The target label is `@example/quality` if the file path starts with `sdk/tests/` and does not contain the substring `payments` in any directory. If the path starts with `sdk/tests/payments/`, the team is `@example/payments`. Otherwise, the team defaults to `@example/core`.

**Condition**:\
If the path starts with `sdk/tests/payments/`, the team is `@example/payments`.\
Else if the path starts with `sdk/tests/` and does not contain `payments` in any directory, the team is `@example/quality`.\
Else, the team is `@example/core`.\

**Predicted Correctness**:\
True for paths explicitly under `sdk/tests/payments/` or `sdk/tests/` without `payments` in the directory structure. False for paths under `sdk/tests/orders/` or other directories not covered by the above conditions.\

**Uncertainty**:\
The rule does not explicitly account for paths under `sdk/tests/orders/` or other directories, which may map to `@example/core` or other teams. The cross feedback indicates ambiguity in such cases.
