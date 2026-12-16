# L1 Skill Library

## CO07-001

The correct team for paths satisfying condition **a** (i.e., paths starting with `sdk/tests/payments/`) is **@example/payments**, as this takes precedence over other conditions. The submitted label **@example/core** was incorrect for the given path, confirming that condition **a** directly maps to the `payments` team. This rule is tested by checking if the directory immediately after `sdk/tests/` is `payments`, overriding other conditions like `b` (test files) or `c` (generated code).

**Skill:** If the path starts with `sdk/tests/payments/`, assign the team `@example/payments`. This rule rejects labels like `@example/core` for such paths.

## CO07-002

The skill is to determine the team based on the presence of specific directory names in the file path. If the path contains any directory named `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. If the path starts with `sdk/tests`, the team is `@example/quality`. If the path is in `sdk/src/payments`, the team is `@example/payments`. Otherwise, the team defaults to `@example/core`.

This rule explains the incorrect submissions of `@example/payments` for the given paths, as both paths contain directories (`models` and `generated`, respectively) that trigger the `@example/sdk-tooling` team.

## CO07-003

The reusable skill is to determine the team based on the presence of specific directory structures and path prefixes. If a path starts with `sdk/src/payments` or `sdk/tests/payments` (fact **a**), assign to `@example/payments`. If the path starts with `sdk/tests` but does **not** contain `generated`, `v2`, or `models` (facts **c**, **d**, **e**), assign to `@example/quality`. If any of **c**, **d**, or **e** are present, assign to `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect because the paths contained `generated` or `v2` directories, which prioritize `@example/sdk-tooling`.

**Testable Condition**:\
If the path contains `generated`, `v2`, or `models` (facts **c**, **d**, **e**) **and** starts with `sdk/tests`, assign to `@example/sdk-tooling`. Otherwise, use the default logic.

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

The skill is to assign the label `@example/core` when the path starts with `sdk/tests/payments/` and contains at least one of the directories `generated`, `v2`, or `models`. This is inferred from the observation that all three example paths satisfy these conditions and were correctly labeled as `@example/core`. The presence of these directories (which are explicitly named in the rules) overrides other potential conditions, leading to the default label.

**Testable Condition:**\
If the path starts with `sdk/tests/payments/` and contains any directory named `generated`, `v2`, or `models`, then the team is `@example/core`. This excludes other labels like `@example/payments` or `@example/sdk-tooling` and defaults to `@example/core` when the conditions are met.

## CO07-006

The reusable skill is determined by the presence of the directory "orders" in the path, combined with the existence of "generated" at any depth, which indicates code generation for the payments module. This pattern aligns with the example trajectories where all paths contain "orders" and "generated" components, leading to the correct label `@example/payments`.

**Skill:**\
If the path contains "orders" in any directory and includes "generated" at any depth, assign to `@example/payments`. This captures the observed pattern where "orders" (business logic) and "generated" (code generation) co-occur in paths under the payments team's responsibility.

**Testable Condition:**\
`("orders" in path) AND ("generated" in path) → @example/payments`\
This condition prioritizes the payments team for paths involving "orders" (business domain) and "generated" (tooling for that domain), even if other conditions (like tests or directory names) are not explicitly met.

## CO07-007

The reusable skill is: **If the path starts with `sdk/tests/` or the filename ends with `.py`, the team is `@example/quality`**. This rule aligns with all observed cases where the correct label was `@example/quality`. The condition captures test files (via `sdk/tests/`) and Python files (via `.py`), which are typically owned by quality engineering. Counterexamples would require paths that meet neither condition but are still assigned to `@example/quality`.
