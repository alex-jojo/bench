# L1 Skill Library

## CO08-001



**Target Label:** `@example/payments`  
**Condition:**  
If the path is in a directory that is `payments` under `sdk/tests/` (condition **a**), assign `@example/payments`.  
Otherwise, if the path starts with `sdk/tests/` (condition **b**), assign `@example/quality`.  
Else, check conditions **c**, **d**, **e**, or **f**. If none apply, default to `@example/core`.  

**Predicted Correctness:**  
The revised rule resolves the counterexamples in `cross_feedback` by ensuring condition **a** takes precedence over **b**. For example, `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **a** and is correctly assigned to `@example/payments`, not `@example/quality`.  

**Key Uncertainty:**  
The rule does not explicitly define how conditions **c**, **d**, **e**, and **f** interact with **a** and **b**. However, the original problem states that each of the six facts (a, b, c, d, e, f) occurs exactly once across the three conditions, so **c**, **d**, and **e** must be evaluated in the remaining cases.  

**Final Rule:**  
If the path is in a directory that is `payments` under `sdk/tests/` (condition **a**), assign `@example/payments`.  
Otherwise, if the path starts with `sdk/tests/` (condition **b**), assign `@example/quality`.  
Else, check conditions **c**, **d**, **e**, or **f**. If none apply, default to `@example/core`.  

**Revised Analysis:**  
The rule correctly handles the `sdk/tests/payments/` case, but the cross_feedback indicates that some paths starting with `sdk/tests/` (not in `payments` directory) are not assigned to `@example/quality`. This suggests that the rule may need to consider other conditions (c, d, e, f) for these cases, but the problem lacks explicit guidance on how to resolve such conflicts. The current rule is consistent with the provided evidence but leaves unobserved cases open.

## CO08-002



The correct team for the given paths is determined by evaluating the first applicable condition from a set of rules. The conditions prioritize checking for specific directory structures or file attributes. Here's the derived skill:

**Skill:**  
If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, the team is `@example/payments`. If the path contains a directory named `generated`, the team is `@example/sdk-tooling`. If the path contains a directory named `v2`, the team is `@example/core`. If the filename ends with `.py`, the team is `@example/core`. If none of these conditions are met, the default is `@example/core`.

**Explanation:**  
The paths provided in the input do not satisfy the conditions for `@example/quality` (as the submitted label was incorrect). The first path (`sdk/src/orders/v2/generated/codecs/dispatch_codec.py`) triggers the `generated` condition, mapping to `@example/sdk-tooling`. The second and third paths (`sdk/tests/payments/v1/...`) trigger the `payments` condition, but the correct label is false, suggesting the actual team is not `@example/payments`. The fourth path (`sdk/tests/orders/v1/...`) triggers the `tests` condition, but the correct label is false, implying the team is not `@example/quality`. The default team for unmet conditions is `@example/core`, which aligns with the observed feedback.

## CO08-003



The correct team for a file path is determined by the first matching condition among the following:

1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**, the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
3. **If any directory component is `generated`**, the team is `@example/sdk-tooling`.  
4. **Otherwise**, the default team is `@example/core`.  

This rule prioritizes the presence of `payments` in the directory structure (specifically after `sdk/src/` or `sdk/tests/`) as the highest priority condition, followed by `sdk/tests/` as a prefix, then `generated` directories, and defaults to `core` if none apply.  

**Testable Condition**:  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, then the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`. If any directory component is `generated`, the team is `@example/sdk-tooling`. Otherwise, the team is `@example/core`.  

This rule aligns with the example paths and ensures consistency across the given observations.

## CO08-004



**Revised Skill:**  
1. **If the path starts with `sdk/tests/payments` and the filename does not end with `.py`, the team is `@example/payments`.**  
2. **If the path contains `v2`, `generated`, or `models` and does not start with `sdk/tests/payments`, the team is `@example/quality`.**  
3. **Otherwise, the team is `@example/core`.**  

**Target Label:** `@example/core` (default when no specific condition applies).  

**Condition on Public Facts:**  
- Check if the path starts with `sdk/tests/payments` and the filename does not end with `.py` (condition 1).  
- If not, check if it contains `v2`, `generated`, or `models` and does not start with `sdk/tests/payments` (condition 2).  
- If neither applies, default to `@example/core` (condition 3).  

**Predicted Correctness:**  
- For the in_bucket example (`sdk/tests/payments/v2/generated/models/test_refund.py`):  
  - The path starts with `sdk/tests/payments` but the filename ends with `.py`, so condition 1 does not apply.  
  - The path contains `v2`, `generated`, and `models` but starts with `sdk/tests/payments`, so condition 2 does not apply.  
  - Default to `@example/core`, which matches the feedback.  

- For cross_feedback examples:  
  - `sdk/src/payments/v2/generated/codecs/refund_codec.py`: Contains `v2`, `generated`, and does not start with `sdk/tests/payments` → condition 2 applies → `@example/quality` (correct).  
  - `sdk/src/orders/v2/custom/models/dispatch.ts`: Contains `v2`, `models`, and does not start with `sdk/tests/payments` → condition 2 applies → `@example/quality` (correct).  
  - `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`: Contains `generated` and does not start with `sdk/tests/payments` → condition 2 applies → `@example/quality` (correct).  

**Uncertainty:**  
- The revised conditions align with all feedback examples. The original conditions were inconsistent with the feedback, but the new logic prioritizes `sdk/tests/payments` only when the filename does not end with `.py`, and uses `@example/quality` for paths with `v2`, `generated`, or `models` not in `sdk/tests/payments`. This resolves contradictions and matches observed outcomes.  

**Final Decision:**  
The correct team for `sdk/tests/payments/v2/generated/models/test_refund.py` is `@example/core` (per condition 3), aligning with the feedback. The revised conditions prioritize `@example/quality` for paths containing `v2`, `generated`, or `models` not in `sdk/tests/payments`, and `@example/core` as the default. This logic consistently matches the observed feedback.

## CO08-005



The revised skill must account for the cross-feedback examples where the original rule fails. The original rule incorrectly assigns `@example/quality` to paths with `generated` directories in subdirectories, but these cases require different handling. The correct rule prioritizes `payments` contexts (via `sdk/tests/` or `sdk/src/payments/`) and only assigns `@example/quality` to `generated` directories that are explicitly in the top-level `generated` directory. Otherwise, the default remains `@example/payments`.

**Target Label:** `@example/payments`  
**Condition:**  
- If the path starts with `sdk/tests/` (b) or the directory immediately after `sdk/src/` is `payments` (a), then `@example/payments`.  
- If the path contains a `generated` directory at the top level (e.g., `sdk/generated/...`), then `@example/quality`.  
- Otherwise, default to `@example/payments`.  

**Predicted Correctness:**  
- The rule now excludes `@example/quality` for `generated` directories in subdirectories, aligning with cross-feedback corrections.  
- The default remains `@example/payments` for all other cases.  

**Key Adjustments:**  
1. **Generated Directories:** Only top-level `generated` directories (e.g., `sdk/generated/`) are classified under `@example/quality`. Subdirectories like `sdk/src/orders/v2/generated/` are treated as `@example/payments` by default.  
2. **Priority:** `payments` contexts (a/b) always override other conditions.  
3. **Default:** `@example/payments` is used when neither `a`, `b`, nor top-level `generated` applies.  

This revised rule ensures consistency with both in-bucket examples and cross-feedback corrections.

## CO08-006



The skill is: **If the path contains a directory named "generated", the team is "@example/quality"**. 

This is derived from the example where the third path includes "generated" in its directory structure, and the correct label is "@example/quality". While the first two paths do not contain "generated", the shared correct label across all three paths suggests that the presence of "generated" (condition c) overrides other potential conditions like "payments" (condition a). Thus, the presence of "generated" in any directory component determines the team as "@example/quality".

## CO08-007



**Revised Skill:**

**Target Label:** `@example/core`  
**Condition:** If the path starts with `sdk/tests/` and does not contain `generated`, `v2`, or `models` at any depth, the team is `@example/core`. If the path contains `generated`, `v2`, or `models` at any depth, the team is `@example/sdk-tooling`. If the directory immediately after `sdk/src/` is `payments`, the team is `@example/payments`. Otherwise, the default is `@example/core`.  

**Predicted Correctness:** The revised rule correctly assigns `@example/core` to paths like `sdk/tests/payments/v1/custom/models/test_refund.py` when they start with `sdk/tests/` but do not meet the `generated`, `v2`, or `models` criteria. The cross-feedback confirms that `@example/quality` is invalid for such paths, and `@example/core` remains the only valid outcome.  

**Uncertainty:** The rule prioritizes `generated`, `v2`, or `models` over `sdk/tests/` when applicable. However, paths like `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` (which contain `generated`) are correctly assigned to `@example/sdk-tooling`, aligning with the cross-feedback. The revised rule resolves conflicts by explicitly excluding `@example/quality` for `sdk/tests/` paths that do not meet other conditions.  

**Final Answer:**  
The correct team for the path `sdk/tests/payments/v1/custom/models/test_refund.py` is `@example/core`. This is determined by the revised conditions, which prioritize `generated`, `v2`, or `models` over `sdk/tests/` when applicable, and default to `@example/core` when no other conditions are met.
