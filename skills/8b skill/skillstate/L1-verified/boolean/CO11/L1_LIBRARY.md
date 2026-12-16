# L1 Skill Library

## CO11-001

**Revised Skill**\
The target label is **@example/payments** for paths under `sdk/tests/payments/` or `sdk/src/payments/`. For paths containing `generated`, `v2`, or `models` in any directory **but not under payments**, assign **@example/sdk-tooling**. For test files not matching these criteria, assign **@example/quality** if they start with `sdk/tests/`, otherwise default to **@example/core**.\

**Condition**:\
1. If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, assign `@example/payments`.\
2. Else, if the path contains `generated`, `v2`, or `models` in any directory **and does not start with `sdk/tests/payments/` or `sdk/src/payments/`**, assign `@example/sdk-tooling`.\
3. Else, if the path starts with `sdk/tests/` (but not payments), assign `@example/quality`.\
4. Default to `@example/core` for all other paths.\

**Predicted Correctness**:\
- True for paths under `sdk/tests/payments/` or `sdk/src/payments/`.\
- True for paths with `generated`, `v2`, or `models` (not under payments).\
- True for test files not under payments or containing those keywords (assigned to `@example/quality`).\
- False for other cases (e.g., non-test files or paths not matching above rules).\

**Uncertainty**:\
- The rule excludes `@example/quality` for paths under `payments` or `generated` directories, but some test files under `payments` or containing `generated`/`models` may still require `@example/quality` in specific cases.\
- The original assumption that all test files not under `payments` default to `@example/core` is invalid; some test files require `@example/quality`.\
- The rule assumes `@example/sdk-tooling` for paths with `generated`, `v2`, or `models` not under `payments`, but exceptions may exist if these directories belong to other teams.\

This revised rule aligns with observed corrections for `payments`, `generated`, and `models` directories while addressing test files and edge cases.

## CO11-002

The reusable skill is to determine the team based on the presence of a `generated` directory in the path. If any directory component is `generated`, the file belongs to `@example/sdk-tooling`. This rule overrides other conditions (like `a` or `b`) and resolves ambiguity in generated code ownership. The incorrect submission of `@example/payments` in the example highlights that `generated` directories are not associated with the payments module, but rather with tooling infrastructure.

**Testable Condition**:\
If the path contains a directory named `generated` (fact `c`), then the team is `@example/sdk-tooling`. This condition explicitly excludes `@example/payments` and aligns with the observed rejection of that label in the case of `generated` directories.

## CO11-003

The revised skill prioritizes condition **a** (payments directory) over condition **c** (generated) and **b** (sdk/tests). If the path contains `payments` as a directory immediately after `sdk/src/` or `sdk/tests/`, it belongs to `@example/payments`. If not, check for `generated` (condition **c**) and assign to `@example/sdk-tooling`. If neither, check for `sdk/tests` (condition **b**) and assign to `@example/quality`. Otherwise, default to `@example/core`.\

**Target label**: `@example/payments` (if condition **a** is met).\
**Condition**: If the path contains a directory named `payments` immediately after `sdk/src/` or `sdk/tests/` (condition **a**), the team is `@example/payments`. If not, and the path contains a directory named `generated` (condition **c**), the team is `@example/sdk-tooling`. If neither, and the path starts with `sdk/tests` (condition **b**), the team is `@example/quality`. Otherwise, default to `@example/core`.\

**Predicted correctness**:\
- Paths with `payments` in the directory (condition **a**) are correctly assigned to `@example/payments`.\
- Paths with `generated` but no `payments` (e.g., `sdk/tests/orders/v1/generated/models/...`) are assigned to `@example/sdk-tooling`.\
- Paths in `sdk/tests/` without `generated` are assigned to `@example/quality`.\
- All other paths default to `@example/core`.\

**Uncertainty**: The rule does not account for cases where `generated` and `payments` coexist (e.g., `sdk/src/payments/v1/generated/models/...`), which may require additional conditions or exceptions not captured in the current framework.

## CO11-004

**Revised Skill**:\
**Target Label**: `@example/core`\
**Condition**:\
1. If any directory component is `models` (condition e), assign to `@example/core`.\
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), assign to `@example/payments`.\
3. If any directory component is `v2` (condition d) or the filename ends with `.py` (condition f), assign to `@example/core`.\
4. If any directory component is `generated` (condition c), assign to `@example/sdk-tooling`.\
5. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`.\
6. Default to `@example/core`.\

**Predicted Correctness**:\
- Paths with `models` or `v2/.py` are prioritized to `@example/core` (resolving conflicts with lower-priority conditions like `generated` or `payments`).\
- `payments` subdirectories under `sdk/src/` or `sdk/tests/` are assigned to `@example/payments` if no higher-priority condition applies (e.g., `models` or `v2/.py`).\
- `generated` directories are assigned to `@example/sdk-tooling` only if no higher-priority condition (e.g., `models`, `v2/.py`, or `payments`) applies.\
- `sdk/tests/` paths are assigned to `@example/quality` unless `models` or `payments` are present.\
- The default `@example/core` ensures consistency for unclassified paths.\

**Uncertainty**:\
- The exact priority between `v2/.py` and `generated` directories may require further validation in edge cases.\
- The original condition order (e.g., `payments` overriding `v2/.py`) may need adjustment to align with cross-feedback examples.\

**Key Adjustments**:\
- Prioritized `models` and `payments` over `v2/.py` and `generated` to resolve conflicts.\
- Ensured `payments` subdirectories under `sdk/src/` or `sdk/tests/` are evaluated after `models` and `v2/.py` to avoid being overridden by `sdk/tests/`.\
- Clarified that `generated` directories are assigned to `@example/sdk-tooling` only if no higher-priority condition applies.\

**Validation**:\
- The revised conditions align with cross-feedback examples where `models` and `payments` correctly override lower-priority paths.\
- The default `@example/core` ensures consistency for unclassified paths, as seen in the in_bucket records.

## CO11-005

The reusable skill is to assign the label `@example/core` when the file path contains any of the directories `generated`, `v2`, or `models`, or when the path starts with `sdk/tests/` or ends with `.py`. This pattern consistently aligns with the correct label across all observed cases, as these conditions indicate code generation, testing infrastructure, or Python-specific files, which are typically managed by the core team.

**Testable Condition:**\
If the path includes `generated`, `v2`, `models`, starts with `sdk/tests/`, or ends with `.py`, then the team is `@example/core`. This excludes other teams by prioritizing these specific markers over broader categories like `payments` or `quality`.

## CO11-006

The reusable skill is: **If the path starts with `sdk/tests/payments` (i.e., the directory immediately after `sdk/tests/` is `payments`), assign the team `@example/payments`**.\

This rule matches both observed cases, where paths like `sdk/tests/payments/v2/...` and `sdk/tests/payments/v1/...` trigger the `payments` team. It prioritizes condition **a** (directory structure) over **b** (prefix check) and avoids ambiguity by explicitly targeting the `payments` subdirectory under `sdk/tests`.

## CO11-007

**Revised Skill:**\
The updated rule prioritizes the presence of `models` or `generated` directories over `sdk/tests/payments` to resolve conflicting ownership claims.\

**Target Label:** `@example/core`\
**Condition:**\
1. If the path contains `models` (fact e) or `generated` (fact c), assign `@example/core`.\
2. If the path is in `sdk/tests/payments/` (fact a), assign `@example/payments`.\
3. If the path starts with `sdk/tests/` (condition b) but does not match rule 1 or 2, assign `@example/quality`.\
4. Default: `@example/sdk-tooling`.\

**Predicted Correctness:**\
- Paths with `models` or `generated` (e.g., `sdk/tests/orders/v1/generated/models/dispatch.test.ts`) are labeled `@example/core`.\
- Paths in `sdk/tests/payments/` (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`) are labeled `@example/payments`.\
- Paths in `sdk/tests/` but not `sdk/tests/payments/` (e.g., `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`) are labeled `@example/quality`.\
- All other paths default to `@example/sdk-tooling`.\

**Uncertainty:**\
Paths in `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`) lack explicit markers and require clarification. The rule resolves counterexamples by prioritizing `models/generated` over `sdk/tests/payments`.

## CO11-008

The revised skill assigns the label **@example/sdk-tooling** if the path starts with `sdk/tests/`. For paths in `sdk/src`, it checks if the directory immediately after `sdk/src/` is `payments` (assigning **@example/payments**). If neither applies, it checks if the path contains `generated` or `v2` (assigning **@example/core**). If none of these conditions are met, the default is **@example/quality**.

**Condition**:\
1. If the path starts with `sdk/tests/` (condition b), assign **@example/sdk-tooling**.\
2. Else, if the directory immediately after `sdk/src/` is `payments` (condition a), assign **@example/payments**.\
3. Else, if the path contains `generated` (c) or `v2` (d), assign **@example/core**.\
4. Default to **@example/quality**.\

**Predicted Correctness**:\
- **In_bucket** examples (all in `sdk/tests/`) correctly map to **@example/sdk-tooling**.\
- **Cross_feedback** counterexamples (e.g., `sdk/src/payments/v2/...`) are excluded from **@example/sdk-tooling** and correctly mapped to **@example/core** or **@example/payments**.\
- Remaining cases (e.g., `sdk/src/orders/...`) default to **@example/quality**.\

**Uncertainty**:\
- Paths in `sdk/src` with neither `payments`, `generated`, nor `v2` are ambiguously assigned to **@example/quality**.\
- The role of `v2` and `generated` in `sdk/src` (e.g., whether they always map to **@example/core**) requires further validation.
