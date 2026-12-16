# L1 Skill Library

## CO03-001

The skill is: If the path satisfies condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), then the correct team is `@example/payments`. This rule overrides other conditions and resolves the label when **a** is true.

**Testable condition**: When the path matches `sdk/src/payments/` or `sdk/tests/payments/` (ignoring deeper `payments` directories), the team is `@example/payments`. This rule is validated by the observation where the path `sdk/src/payments/v1/generated/models/refund.ts` satisfied **a** but was incorrectly labeled as `@example/core`. The rejection of `@example/core` confirms that **a** directly maps to `@example/payments`.

This skill is consistent with the structure of the path and the priority of condition **a** over other rules.

## CO03-002

The reusable skill is to prioritize checking for the presence of directories named `generated`, `v2`, or `models` in the path. If any of these directories exist at any depth, the file belongs to the **@example/quality** team. If not, check if the path starts with `sdk/src/payments` (assigning to **@example/payments**), then `sdk/tests` (assigning to **@example/sdk-tooling**), and default to **@example/core** otherwise. This rule overrides the `payments` directory if generated code or versioned directories are present, as these often indicate test infrastructure or code generation tools.

**Testable condition**:\
If the path contains `generated`, `v2`, or `models` as a directory component, the team is **@example/quality**. Otherwise, if the path starts with `sdk/src/payments`, the team is **@example/payments**. If the path starts with `sdk/tests`, the team is **@example/sdk-tooling**. Default to **@example/core** if none of the above apply.

## CO03-003

The reusable skill determines ownership by prioritizing conditions in this order:\
1. **If the path is in `sdk/src/payments/` or `sdk/tests/payments/`** (condition `a`), assign to `@example/payments`.\
2. **If the path starts with `sdk/tests/`** (condition `b`), assign to `@example/core`.\
3. **If the path contains `generated`, `v2`, or `models`** (conditions `c`, `d`, or `e`), assign to `@example/sdk-tooling`.\
4. **Otherwise**, default to `@example/quality`.\

This rule ensures that paths in payment-related directories (e.g., `sdk/src/payments/`) are owned by `@example/payments`, test files in `sdk/tests/` are assigned to `@example/core`, generated or model-related files go to `@example/sdk-tooling`, and all other files default to `@example/quality`. The incorrect submission of `@example/quality` in the observation indicates that the correct team was determined by a higher-priority condition (e.g., `sdk/tests/` or `generated`).

## CO03-004

The correct team for a file path is determined by the first true condition among the following priority rules:\
1. **If** the path is under `sdk/src/payments/` or `sdk/tests/payments/` (a), assign to `@example/payments`.\
2. **Else if** the path starts with `sdk/tests/` (b), assign to `@example/quality`.\
3. **Else if** any directory component is `generated`, `v2`, `models`, or the filename ends with `.py` (c/d/e/f), assign to `@example/core`.\
4. **Else**, default to `@example/sdk-tooling`.\

The submitted label `@example/sdk-tooling` was incorrect in both observations, indicating the correct labels were determined by earlier conditions (e.g., `@example/payments` for `sdk/src/payments/...` or `@example/core` for paths with `models` or `.py`). This rule prioritizes explicit payment-related paths and core utilities (models, generated code, or Python files) over generic tooling.

## CO03-005

The reusable skill is to determine the team based on the presence of a directory named `models` in the path. If such a directory exists, the team is `@example/core`. This rule aligns with the provided observation where the path includes `models`, leading to the correct label `@example/core`. The condition is testable and directly maps to the observed outcome.

**Skill:**\
If the path contains a directory named `models` (fact `e`), assign the team `@example/core`. Otherwise, evaluate subsequent conditions.

## CO03-006

The reusable skill is determined by checking if the path starts with `sdk/src/payments/` (condition **a**) or includes the directory `generated` (condition **c**) and the filename ends with `.py` (condition **f**). If either condition is met, the team is **@example/payments**. This rule aligns with the two observations, where the first path matches **a** and the second matches **c** and **f**. The conditions are prioritized in order, and the default (if none apply) would map to another team.

**Testable Condition:**\
If **a** is true **or** (**c** and **f**) are true, then the label is **@example/payments**.\
This rule excludes the submitted label only when neither condition is met, ensuring correctness for the observed cases.

## CO03-007

The skill is: If the path starts with `sdk/tests/` (condition b), then the team is `@example/quality`. If the path contains a directory named `v2` (condition d), then the team is `@example/core`. If the path contains a directory named `models` (condition e), then the team is `@example/core`. Otherwise, default to `@example/payments`. This skill aligns with the observation that all submitted paths with `sdk/tests/` or `v2/models` are assigned to `@example/quality` or `@example/core`, while others default to `@example/payments`.

## CO03-008

The reusable skill is to determine the team based on whether the path starts with `sdk/tests/` and contains any directory named `generated`, `v2`, or `models`. This condition overrides other checks, as evidenced by the example where paths satisfying this criterion are correctly labeled under `@example/sdk-tooling`.

**Testable Condition:**\
If the path begins with `sdk/tests/` (fact **b**) and includes any directory named `generated`, `v2`, or `models` (facts **c**, **d**, or **e**), then the team is `@example/sdk-tooling`. This rule applies even if other conditions (like **a**) are also true, as demonstrated by the example paths.

**Skill Explanation:**\
The team ownership for test files in the `sdk/tests/payments` directory is determined by the presence of `v2`, `generated`, or `models` subdirectories, which are associated with SDK tooling infrastructure. This rule ensures that files related to versioning, code generation, or model testing are consistently routed to the appropriate team.
