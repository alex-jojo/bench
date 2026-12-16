# L1 Skill Library

## CO02-001

The reusable skill is to determine the correct team by evaluating the path against the following priority rules:\
1. **@example/payments** if the path starts with `sdk/src/payments/` (condition a).\
2. **@example/quality** if the path starts with `sdk/tests/` (condition b).\
3. **@example/sdk-tooling** if any directory component is `generated`, `v2`, or `models` (conditions c/d/e).\
4. **@example/core** as a default if none of the above apply.\

The incorrect submission of `@example/core` was rejected because the paths met higher-priority conditions (e.g., `sdk/src/payments/`, `sdk/tests/`, or `generated`/`models` directories). This highlights that the default label should only apply when no other conditions are satisfied.

## CO02-002

**Revised Skill**\
**Target Label**: `@example/sdk-tooling`\
**Condition**: If the path contains any directory named `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`, **unless** the path is explicitly in `sdk/src/payments` or `sdk/tests/payments` and the filename ends with `.py`. This overrides the default `@example/payments` only for paths in `sdk/src/payments` or `sdk/tests/payments` **when none of these directories** (`generated`, `v2`, `models`) are present.\

**Predicted Correctness**:\
- For paths in `sdk/src/payments` or `sdk/tests/payments` **without** `generated`, `v2`, or `models`, the default `@example/payments` applies **unless** the filename ends with `.py`.\
- For paths in `sdk/src/payments` or `sdk/tests/payments` **with** `generated`, `v2`, or `models`, the team is `@example/sdk-tooling` **unless** the filename ends with `.py`.\
- For paths outside `sdk/src/payments` or `sdk/tests/payments`, the presence of `generated`, `v2`, or `models` always assigns `@example/sdk-tooling`.\

**Uncertainty**:\
The rule does not account for cases where `generated`, `v2`, or `models` directories are present but the correct team is `@example/core` or `@example/quality`, particularly when the filename ends with `.py`. These exceptions remain unexplained by the current conditions.\

**Key Adjustments**:\
- The condition explicitly prioritizes `generated`, `v2`, and `models` directories over other rules, ensuring `@example/sdk-tooling` is assigned when these directories exist, **except** for `.py` files in `sdk/src/payments` or `sdk/tests/payments`.\
- The default `@example/payments` applies only to paths in `sdk/src/payments` or `sdk/tests/payments` **without** the flagged directories **and** **without** `.py` filenames.\
- The rule avoids assigning `@example/sdk-tooling` to files in `sdk/src/payments` or `sdk/tests/payments` unless explicitly required by the presence of the flagged directories or the filename ending with `.py`.\

**Validation Against Evidence**:\
- **Correct Cases**: Paths like `sdk/src/payments/v2/custom/models/refund.py` (assigned to `@example/core`) and `sdk/tests/payments/v1/generated/models/test_refund.py` (assigned to `@example/quality`) are excluded from the rule due to the `.py` filename, aligning with the adjusted condition.\
- **Uncertain Cases**: The rule does not address scenarios where `generated`, `v2`, or `models` directories coexist with other team-specific patterns (e.g., `.py` files in `sdk/src/payments` being assigned to `@example/core`). These exceptions remain unexplained.

## CO02-003

**Revised Skill:**\
The target label is **@example/core** by default. Paths starting with `sdk/tests/` are assigned to **@example/quality**. Paths in `sdk/src/payments/` or `sdk/tests/payments/` are assigned to **@example/payments**. Paths containing `generated` are assigned to **@example/sdk-tooling** only if they don’t match the above rules. Paths with `v2` in any directory are assigned to **@example/payments** if not covered by earlier rules.\

**Condition:**\
1. If the path starts with `sdk/tests/` (condition **b**), assign to **@example/quality**.\
2. Else if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), assign to **@example/payments**.\
3. Else if the path contains `v2` (condition **d**) and does not match **a** or **b**, assign to **@example/payments**.\
4. Else if the path contains `generated` (condition **c**) and does not match **a** or **b**, assign to **@example/sdk-tooling**.\
5. Otherwise, default to **@example/core**.\

**Predicted Correctness:**\
The revised condition resolves conflicts by prioritizing **b** (tests paths) over **a** (payments directories). It explicitly includes **v2** as a payment indicator, addressing cross_feedback examples where paths like `sdk/src/orders/v2/...` are correctly assigned to **@example/payments**. Paths with `generated` are mapped to **@example/sdk-tooling** only when unambiguous. Ambiguous cases default to **@example/core**.\

**Target Label:** @example/core\
**Condition:**\
If the path starts with `sdk/tests/`, assign to **@example/quality**. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to **@example/payments**. If the path contains `v2` and does not match the above, assign to **@example/payments**. If the path contains `generated` and does not match the above, assign to **@example/sdk-tooling**. Otherwise, default to **@example/core**.\
**Predicted Correctness:** The skill now correctly identifies **@example/quality** for `sdk/tests/` paths, **@example/payments** for `sdk/src/payments/` paths and paths with `v2`, and **@example/sdk-tooling** for `generated` paths not covered by the first two rules. Ambiguous cases default to **@example/core**.\

**Uncertainty:**\
Paths with `v2` in non-payments directories may still be ambiguous. The presence of `models` or other components is not explicitly addressed, leaving room for further refinement.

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
