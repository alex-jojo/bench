# L1 Skill Library

## CO11-001

The skill is to assign the team `@example/quality` for any path starting with `sdk/tests/`. If none of the conditions (a, b, c/d/e) apply, default to `@example/core`. This rule is validated by the observation where paths under `sdk/tests/` were incorrectly labeled as `@example/core`, indicating the correct team is `@example/quality` for test files.

**Testable Condition**:\
If the path starts with `sdk/tests/` (condition b), assign `@example/quality`. Otherwise, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), or if any directory component is `generated`, `v2`, or `models` (condition c/d/e). If none match, default to `@example/core`.\

This rule excludes `@example/core` for test files, aligning with the observed incorrect submission.

## CO11-002

The reusable skill is to determine the team based on the presence of a `generated` directory in the path. If any directory component is `generated`, the file belongs to `@example/sdk-tooling`. This rule overrides other conditions (like `a` or `b`) and resolves ambiguity in generated code ownership. The incorrect submission of `@example/payments` in the example highlights that `generated` directories are not associated with the payments module, but rather with tooling infrastructure.

**Testable Condition**:\
If the path contains a directory named `generated` (fact `c`), then the team is `@example/sdk-tooling`. This condition explicitly excludes `@example/payments` and aligns with the observed rejection of that label in the case of `generated` directories.

## CO11-003

The skill is to prioritize the presence of a directory named `generated` (condition c) over the path starting with `sdk/tests` (condition b). If a path contains `generated` at any depth, it belongs to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests`, it belongs to `@example/quality`. This rule explains why the incorrect label `@example/quality` was submitted for paths with `generated` directories, as those paths should instead be assigned to `@example/sdk-tooling`.

**Testable condition**:\
If the path contains a directory named `generated` (condition c), the team is `@example/sdk-tooling`. If not, and the path starts with `sdk/tests` (condition b), the team is `@example/quality`. Otherwise, use the default.

## CO11-004

The reusable skill is to determine the team based on the path's directory structure and filename, prioritizing conditions in the following order:\
1. **If the path starts with `sdk/tests/` (condition b)**, assign to `@example/quality`.\
2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)**, assign to `@example/payments`.\
3. **If any directory component is `models` (condition e)**, assign to `@example/core`.\
4. **If any directory component is `generated` (condition c)**, assign to `@example/sdk-tooling`.\
5. **If any directory component is `v2` (condition d)**, assign to `@example/core`.\
6. **If the filename ends with `.py` (condition f)**, assign to `@example/core`.\
7. **Default to `@example/core`** if none of the above apply.\

This rule ensures that paths in `sdk/tests/` (quality), `sdk/src/payments/` (payments), or containing `models` (core) take precedence, while `generated` directories are only assigned to `sdk-tooling` if no higher-priority condition applies. The incorrect submission for `sdk/src/orders/v2/generated/models/refund.ts` was ruled out because the presence of `models` (condition e) overrides `generated` (condition c).

## CO11-005

The reusable skill is to assign the label `@example/core` when the file path contains any of the directories `generated`, `v2`, or `models`, or when the path starts with `sdk/tests/` or ends with `.py`. This pattern consistently aligns with the correct label across all observed cases, as these conditions indicate code generation, testing infrastructure, or Python-specific files, which are typically managed by the core team.

**Testable Condition:**\
If the path includes `generated`, `v2`, `models`, starts with `sdk/tests/`, or ends with `.py`, then the team is `@example/core`. This excludes other teams by prioritizing these specific markers over broader categories like `payments` or `quality`.

## CO11-006

The reusable skill is: **If the path starts with `sdk/tests/payments` (i.e., the directory immediately after `sdk/tests/` is `payments`), assign the team `@example/payments`**.\

This rule matches both observed cases, where paths like `sdk/tests/payments/v2/...` and `sdk/tests/payments/v1/...` trigger the `payments` team. It prioritizes condition **a** (directory structure) over **b** (prefix check) and avoids ambiguity by explicitly targeting the `payments` subdirectory under `sdk/tests`.

## CO11-007

The skill is: If the path starts with `sdk/tests/` (condition b), assign the team `@example/quality`. This rule aligns with the observation where the path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/quality`. The presence of `sdk/tests/` in the path triggers this rule, overriding other conditions (like `v2` in directory `d`) due to the ordered evaluation. This skill is testable by checking if the path begins with `sdk/tests/`, and it excludes other labels for this case.

## CO11-008

The skill is to assign the label **@example/sdk-tooling** when the file path starts with `sdk/tests/` or contains a directory named `v2` or `generated`. This is determined by evaluating the conditions in order: if any of these directories or the `tests` prefix is present, the team is `@example/sdk-tooling`.

**Testable Condition**:\
If the path starts with `sdk/tests/` (condition b), contains `v2` (d), or includes `generated` (c), then the label is **@example/sdk-tooling**.\

This rule aligns with the examples where all three paths satisfy at least one of these conditions, and the correct label is consistently `@example/sdk-tooling`. The presence of `generated` or `v2` in the directory structure further reinforces this pattern, as these directories often relate to tooling or infrastructure code.
