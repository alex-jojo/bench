# L1 Skill Library

## CO10-001



The reusable skill is: **If the path starts with `sdk/tests/`, the team is `@example/quality`. If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments`. If any directory in the path is `generated`, the team is `@example/sdk-tooling`. Otherwise, the default team is `@example/core`.**  

This rule prioritizes checking the path's starting directory (`sdk/tests/`) first, then the immediate `payments` subdirectory under `sdk/src/`, followed by any `generated` directory, and defaults to `@example/core` if none of these conditions apply. The two observed cases reject `@example/core` because the first condition (`sdk/tests/`) or the second condition (`payments` under `sdk/src/`) was met, confirming the rule's validity.

## CO10-002



The correct team for a file path is determined by checking specific directory components. If the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains the directory `generated`, the team is `@example/sdk-tooling`. This is derived from the example paths provided, where the second path (`sdk/tests/payments/...`) starts with `sdk/tests/` and the first path (`sdk/src/orders/v2/generated/...`) contains `generated`. The submitted label `@example/payments` was incorrect for both, confirming that these conditions override the default team assignment. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains a directory component `generated`, the team is `@example/sdk-tooling`.

## CO10-003



The skill is: **Determine the team based on the path's directory structure, prioritizing specific conditions in order.**  
- **First**, check if the path contains `payments` immediately after `sdk/src/` or `sdk/tests/` (condition a). If true, the team is `@example/payments`.  
- **Next**, if the path starts with `sdk/tests/` (condition b), the team is `@example/quality`.  
- **Then**, if any of the directories `generated`, `v2`, or `models` appear at any depth (conditions c, d, e), the team is `@example/sdk-tooling`.  
- **Finally**, if none of the above apply, default to `@example/core`.  

This rule prioritizes `payments` directories over `tests` paths and `generated`/`models` directories, ensuring consistent team assignment based on hierarchical and contextual clues in the file path.

## CO10-004



The skill is: **If the path starts with `sdk/tests/`, the team is `@example/quality`**.  

**Testable Condition**:  
If the path begins with `sdk/tests/` (rule b), then the team is `@example/quality`. Otherwise, check for the presence of a `generated` directory (rule c) or a `payments` directory after `sdk/src/` (rule a), and assign the team accordingly. If none of these apply, the default team is `@example/sdk-tooling`.  

**Rationale**:  
- The second and third paths in the example start with `sdk/tests/`, matching rule b, which maps to `@example/quality`.  
- The first path includes a `generated` directory (rule c), which would map to `@example/core` if c is prioritized over b.  
- The submitted label `@example/sdk-tooling` was incorrect, indicating that rule b (tests) or c (generated) should override the default.  
- The skill avoids assuming the default unless all conditions (a, b, c) are false, ensuring accuracy for paths in `sdk/tests/` or with `generated` directories.

## CO10-005



The reusable skill is: **If the file path contains a directory named "generated", then the team is "@example/core"**. 

This is derived from the example where the path `sdk/src/orders/v1/generated/models/dispatch.ts` includes the "generated" directory, and the correct label was "@example/core". The rule applies because the presence of "generated" satisfies condition c, which maps to the team "@example/core" based on the example's outcome. This rule aligns with the observation that the generated directory in the path directly correlates with the team label, even though the default option might otherwise be used. The skill is testable by checking for the presence of "generated" in any file path, and it resolves the example correctly.

## CO10-006



The skill is: If the path contains the directory `payments` at any level (not just immediately after `sdk/src/`), then the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains `generated`, `v2`, or `models` in any directory, the team is determined by the first matching condition. If none of these apply, the default team is `@example/core`. 

This rule accounts for the example where the path `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` is correctly labeled as `@example/payments`, implying that the presence of `payments` in the directory hierarchy (even indirectly) overrides other conditions.

## CO10-007



The skill is: **If the path starts with `sdk/tests/`, the label is `@example/quality`**. 

**Rationale**:  
The two observed paths both begin with `sdk/tests/`, and the submitted label was correct (`@example/quality`). This suggests that paths in the `sdk/tests/` directory are consistently assigned to the `quality` team. While other conditions (like `a`, `c`, `d`, or `e`) might apply in some cases, the example explicitly confirms that `sdk/tests/` paths map to `quality` when no other conditions are met. This rule aligns with the observed data and avoids overcomplicating the logic. 

**Testable Condition**:  
If the path starts with `sdk/tests/`, then the label is `@example/quality`.  
This excludes other teams unless additional conditions (e.g., `generated`, `v2`, or `models`) are explicitly met, which are not required in this example.

## CO10-008



The skill is that if a file path is located under `sdk/src/payments` or `sdk/tests/payments` (triggering condition **a** or **b**) and the filename ends with `.py` (condition **f**), then the label is `@example/sdk-tooling`. This applies to all provided examples, where paths under `payments` with `.py` files consistently map to the label. The presence of `v2` or `generated` directories (conditions **d** or **c**) is not required, but the combination of `payments`-related directories and `.py` files reliably identifies the team. 

**Testable condition**:  
If the path starts with `sdk/src/payments` or `sdk/tests/payments` (**a** or **b**) **and** the filename ends with `.py` (**f**), then the label is `@example/sdk-tooling`.  
**Rejection**: If the path does not meet this combination, the label is not `@example/sdk-tooling`.
