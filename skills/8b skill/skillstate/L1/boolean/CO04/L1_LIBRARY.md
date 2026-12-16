# L1 Skill Library

## CO04-001

The reusable skill is to determine the team based on the directory structure. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. This rule overrides other conditions (like `v1` or `generated` directories) because the presence of `payments` immediately after `sdk/src` or `sdk/tests` explicitly identifies the module. The incorrect submission of `@example/core` in the example highlights that files in `payments/` directories belong to the payments team, not core.

**Testable condition:**\
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, then the team is `@example/payments`. This rule applies regardless of deeper directories like `v1`, `generated`, or filenames.

## CO04-002

The skill is to prioritize the presence of directories named `generated`, `v2`, or `models` in the path, which indicates the file belongs to the SDK tooling team. This overrides the default payment module assignment when these directories are present.

**Testable Condition:**\
If the path contains any directory named `generated`, `v2`, or `models` (regardless of depth), assign the team `@example/sdk-tooling`. This rule takes precedence over other conditions like `a` (payment module) or `b` (tests). The filename's suffix (`.py`) and other factors are irrelevant.

**Rationale:**\
The example path (`sdk/src/payments/v2/generated/models/refund.py`) includes `v2`, `generated`, and `models` directories, which strongly suggest SDK tooling (e.g., code generation, versioning, or model definitions). The incorrect label `@example/payments` highlights that the payment module rule (`a`) is not sufficient in this case, as the file's structural context (tooling-specific directories) overrides it. This skill ensures tooling-related files are correctly routed to the appropriate team.

## CO04-003

The skill is to determine the team based on the priority of conditions:\
1. If the path satisfies **condition a** (payments directory immediately after `sdk/src/` or `sdk/tests/`), assign `@example/payments`.\
2. If not, check **condition b** (path starts with `sdk/tests/`), assign `@example/quality`.\
3. If neither, check **condition c/d/e** (any occurrence of `generated`, `v2`, or `models` at any depth), assign `@example/sdk-tooling`.\
4. Default to `@example/core` if none of the above apply.\

**Testable Condition**:\
If the path matches `sdk/src/payments/` or `sdk/tests/payments/` (condition a), the team is `@example/payments`. Otherwise, if it starts with `sdk/tests/` (condition b), the team is `@example/quality`. If it contains `generated`, `v2`, or `models` (condition c/d/e), the team is `@example/sdk-tooling`. All other paths default to `@example/core`.\

**Rejection**: The label `@example/quality` is incorrect for paths that satisfy condition a or c/d/e, as these conditions take precedence.

## CO04-004

The skill is determined by evaluating the path against the conditions in order. When a path starts with `sdk/tests/` (condition b), it belongs to the **@example/quality** team. This is inferred because the submitted label `@example/sdk-tooling` was incorrect for the given path, which matches condition b. The presence of `generated` (c), `v1` (not d), or `models` (e) does not override condition b due to evaluation order. Thus, the testable condition is: **if the path starts with `sdk/tests/`, the label is @example/quality**. This rule rejects `@example/sdk-tooling` for such paths.

## CO04-005

The reusable skill is to determine ownership based on the directory structure. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the file belongs to the `@example/payments` team. This rule prioritizes the immediate `payments` directory after `sdk/src/` or `sdk/tests/`, overriding deeper subdirectories like `v2`, `generated`, or `models`. The filename extension (e.g., `.py`, `.ts`) or other nested directories do not affect this decision.

**Testable Condition:**\
If the path satisfies condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), then the team is `@example/payments`. This rule is validated by the observed trajectories where all correct labels align with this condition.

## CO04-006

The reusable skill is: **If the path starts with `sdk/tests/` (condition b), then assign the team `@example/quality`**. This rule aligns with the observation where the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled as `@example/quality`. The condition b takes precedence over other potential rules (e.g., `generated`, `v2`, or `models` directories) due to its explicit placement in the ordered conditions. This ensures consistency for test files in the `sdk/tests/` hierarchy, which are typically owned by the quality team.

## CO04-007

The team is **@example/sdk-tooling** when the path starts with `sdk/tests/` or contains a directory named `generated`, `v2`, `models`, or ends with `.py`. This condition captures all three observed cases, where the paths either belong to test directories, involve generated code, or are Python files. The rule prioritizes `sdk/tests/` (rule b) first, then checks for `generated`/`v2`/`models` (rules c/d/e) or `.py` files (rule f) as secondary criteria.
