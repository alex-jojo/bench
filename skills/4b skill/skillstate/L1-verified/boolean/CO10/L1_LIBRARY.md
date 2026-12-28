# L1 Skill Library

## CO10-001



The revised skill must prioritize the presence of `generated` directories over the `sdk/tests/` and `payments` conditions, as the original rule's order is contradicted by cross-feedback examples. 

**Target Label**: `@example/payments` (based on the path `sdk/src/payments/v2/custom/models/refund.py` where the correct team is `@example/sdk-tooling`, but this contradicts the original rule, indicating the need for reevaluation).

**Condition**:  
If the path contains a `generated` directory, the team is `@example/sdk-tooling`.  
If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments`.  
If the path starts with `sdk/tests/`, the team is `@example/quality`.  
Otherwise, the default is `@example/core`.  

**Predicted Correctness**:  
The original rule's order is invalid. The correct conditions must prioritize `generated` directories first, then `payments` under `sdk/src/`, then `sdk/tests/`. This aligns with cross-feedback examples where `generated` directories override other conditions.  

**Uncertainty**:  
The cross-feedback example `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` (correct: false) suggests the team is not `@example/quality`, but the original rule would have assigned it. This indicates the need for further clarification on how `sdk/tests/` interacts with other conditions.  

**Final Skill**:  
The team is determined by:  
1. **`generated` directories** → `@example/sdk-tooling`.  
2. **`payments` under `sdk/src/`** → `@example/payments`.  
3. **`sdk/tests/`** → `@example/quality`.  
4. Default → `@example/core`.  

This revised order resolves contradictions in cross-feedback examples, prioritizing `generated` directories over other conditions.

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



The revised skill is structured as follows:

**Target Label:** `@example/payments`  
**Condition:**  
1. If the path contains the directory `payments` immediately after `sdk/src/` (i.e., `sdk/src/payments/` or `sdk/tests/payments/`), then the team is `@example/payments`.  
2. Else, if the path starts with `sdk/tests/`, the team is `@example/quality`.  
3. Else, if the path contains `generated`, `v2`, or `models` in any directory (not necessarily immediately), the team is determined by the first matching condition.  
4. If none of the above apply, the default team is `@example/core`.  

**Predicted Correctness:**  
- The first condition (checking for `payments` immediately after `sdk/src/`) is critical to avoid misclassifying paths under `sdk/tests/payments` as `@example/payments` (as seen in cross_feedback examples).  
- The second condition (path starting with `sdk/tests/`) overrides the first in cases where the path is under `sdk/tests/`, even if `payments` is present.  
- The third condition (checking for `generated`, `v2`, or `models`) is applied only if the first two conditions fail.  
- The default is used when no other conditions apply.  

**Key Adjustments:**  
- The original rule incorrectly allowed `payments` in any directory (e.g., `sdk/tests/payments/`) to trigger `@example/payments`. Cross_feedback examples show that such paths should instead be classified as `@example/quality` (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`).  
- The revised rule ensures that `payments` is only considered under `sdk/src/payments/`, not `sdk/tests/payments/`, aligning with the observed correctness in cross_feedback.  
- The second condition (`sdk/tests/`) takes precedence over the first, ensuring test files are correctly labeled as `@example/quality` even if `payments` is in the path.  

**Uncertainty:**  
- The third condition (checking for `generated`, `v2`, or `models`) may conflict with the first two conditions in edge cases (e.g., `sdk/tests/payments/v2/models/file.py`). However, the observed correctness in cross_feedback suggests that such paths are classified as `@example/quality` (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`).  
- The default (`@example/core`) is used only when no other conditions apply, which is consistent with the in_bucket examples.  

This revised rule aligns with the observed correctness in both in_bucket and cross_feedback records.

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
