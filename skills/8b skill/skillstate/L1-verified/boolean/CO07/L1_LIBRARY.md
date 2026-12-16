# L1 Skill Library

## CO07-001

The correct team for paths satisfying condition **a** (i.e., paths starting with `sdk/tests/payments/`) is **@example/payments**, as this takes precedence over other conditions. The submitted label **@example/core** was incorrect for the given path, confirming that condition **a** directly maps to the `payments` team. This rule is tested by checking if the directory immediately after `sdk/tests/` is `payments`, overriding other conditions like `b` (test files) or `c` (generated code).

**Skill:** If the path starts with `sdk/tests/payments/`, assign the team `@example/payments`. This rule rejects labels like `@example/core` for such paths.

## CO07-002

The skill is to determine the team based on the presence of specific directory names in the file path. If the path contains any directory named `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. If the path starts with `sdk/tests`, the team is `@example/quality`. If the path is in `sdk/src/payments`, the team is `@example/payments`. Otherwise, the team defaults to `@example/core`.

This rule explains the incorrect submissions of `@example/payments` for the given paths, as both paths contain directories (`models` and `generated`, respectively) that trigger the `@example/sdk-tooling` team.

## CO07-003

**Revised Skill**:\
The target label is `@example/payments`. The condition prioritizes paths matching `sdk/src/payments` or `sdk/tests/payments` (fact **a**) as the sole trigger for `@example/payments`. If the path is under `sdk/tests` and contains `generated`, `v2`, or `models` (facts **c**, **d**, **e**), assign to `@example/sdk-tooling`. If the path starts with `sdk/tests` but lacks these conditions, assign to `@example/quality`. All other cases default to `@example/core`.\

**Predicted Correctness**: True (counterexamples are resolved by explicitly prioritizing `payments` directories over `generated`, `v2`, or `models` in `sdk/tests`).\

**Uncertainty**: Paths under `sdk/src` or `sdk/tests` that are not explicitly `payments` directories (e.g., `sdk/src/orders`) may still require further context to determine ownership. The exact hierarchy of `generated`, `v2`, or `models` directories under non-`payments` modules remains ambiguous.\

**Key Adjustments**:\
1. **Prioritize `payments` directories**: The original skill incorrectly allowed `generated`, `v2`, or `models` in `sdk/tests/payments` paths to override `payments` ownership. This was resolved by placing `fact a` first.\
2. **Clarify `sdk/tests` hierarchy**: Paths under `sdk/tests` but not `payments` are now explicitly assigned to `@example/quality` unless they contain `generated`, `v2`, or `models`.\
3. **Default behavior**: All non-`payments` paths not matching the above rules fall to `@example/core`.\

**Counterexamples Resolved**:\
- Paths like `sdk/tests/payments/v1/generated/models/test_refund.py` are now assigned to `@example/payments`, aligning with their `payments` directory.\
- Paths like `sdk/src/orders/v2/generated/models/dispatch.ts` default to `@example/core`, avoiding incorrect `@example/payments` assignments.\

**Remaining Ambiguity**:\
- Non-`payments` directories under `sdk/src` or `sdk/tests` (e.g., `sdk/src/orders`) may still belong to `@example/core` or `@example/payments`, requiring additional context.\
- The role of `generated`, `v2`, or `models` in non-`payments` modules (e.g., `sdk/src/orders`) remains unclear.

## CO07-004

The skill is determined by evaluating the path against the following priority rules:\
1. **If the path starts with `sdk/tests/payments/` (condition a)** → assign to `@example/payments`.\
2. **If the path starts with `sdk/tests/` (condition b)** → assign to `@example/quality`.\
3. **If the path contains `generated`, `v2`, or `models` in any directory (condition c/d/e)** → assign to `@example/sdk-tooling`.\
4. **If none of the above apply (default)** → assign to `@example/core`.\

**Testable Condition**:\
The submitted label `@example/sdk-tooling` is incorrect for all observed paths because:\
- Paths under `sdk/tests/payments/` (e.g., `sdk/tests/payments/v1/generated/models/test_refund.py`) satisfy **condition a**, mapping to `@example/payments`.\
- Paths with `generated` in the directory (e.g., `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`) satisfy **condition c**, mapping to `@example/sdk-tooling`.\
- However, the correct label for `@example/sdk-tooling` is excluded in the feedback, indicating the actual team for these paths is **not** `@example/sdk-tooling`.\

This rule avoids assigning `@example/sdk-tooling` to paths that trigger **condition a** (payments) or **condition b** (quality), aligning with the observed incorrect submissions.

## CO07-005

The revised skill assigns the label `@example/core` when the path starts with `sdk/tests/payments/` and contains at least one of the directories `generated`, `v2`, or `models`. However, this rule is **not universally correct** due to counterexamples where such paths belong to other teams like `@example/payments` or `@example/quality`. The presence of these directories alone is insufficient to conclusively determine ownership.\

**Condition:**\
If the path starts with `sdk/tests/payments/` and contains any directory named `generated`, `v2`, or `models`, then the team is `@example/core`.\

**Predicted Correctness:**\
- **True** for paths in `sdk/tests/payments/` with `generated`, `v2`, or `models` (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py`).\
- **False** for paths in `sdk/tests/payments/` with these directories but labeled differently (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py` in cross-feedback).\
- **Unknown** for paths not meeting the condition (e.g., `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`).\

**Uncertainty:**\
The rule does not account for cases where paths in `sdk/tests/payments/` with these directories might belong to other teams. The presence of `generated`, `v2`, or `models` alone is insufficient to conclusively determine the team.

## CO07-006

The revised skill prioritizes paths containing **"orders" in any directory** (rule a) or **"generated" at any depth** (rule c), assigning them to `@example/payments`. This captures the observed pattern where "orders" (business logic) and "generated" (tooling for that domain) co-occur in paths under the payments team's responsibility.

**Skill:**\
If the path contains "orders" in any directory **OR** includes "generated" at any depth, assign to `@example/payments`. This accounts for both business logic (orders) and code generation (generated) as key indicators of the payments team's ownership.

**Testable Condition:**\
`("orders" in path) OR ("generated" in path) → @example/payments`\

**Predicted Correctness:**\
True for paths with "orders" (e.g., `sdk/tests/orders/...`) or "generated" (e.g., `sdk/src/orders/v1/generated/...`). False for paths with neither (e.g., `sdk/tests/payments/...` labeled as core) or conflicting cases (e.g., `sdk/tests/orders/v2/custom/...` labeled as quality).\

**Uncertainty:**\
The rule does not explicitly address cases where "orders" and "generated" coexist but are labeled differently (e.g., `sdk/tests/payments/v2/generated/...` → core). Such exceptions remain unobserved.

## CO07-007

The reusable skill is: **If the path starts with `sdk/tests/` or the filename ends with `.py`, the team is `@example/quality`**. This rule aligns with all observed cases where the correct label was `@example/quality`. The condition captures test files (via `sdk/tests/`) and Python files (via `.py`), which are typically owned by quality engineering. Counterexamples would require paths that meet neither condition but are still assigned to `@example/quality`.
