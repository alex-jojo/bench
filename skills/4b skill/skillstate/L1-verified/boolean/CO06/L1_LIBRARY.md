# L1 Skill Library

## CO06-001



The correct team for the given paths is determined by checking the presence of specific directory structures. If the path starts with `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/` but not `sdk/tests/payments/`, the team is `@example/quality`. If any of the directories `generated`, `v2`, or `models` appear in the path (regardless of depth), the team is `@example/sdk-tooling`. If none of these conditions apply, the default is `@example/core`. 

**Testable Condition**:  
If the path starts with `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/` but not `sdk/tests/payments/`, the team is `@example/quality`. If any directory component is `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. Otherwise, the team is `@example/core`.  

This logic aligns with the provided examples and ensures consistent classification based on the structure of the file paths.

## CO06-002



The revised skill is:  
**If the path contains `generated` (c), the team is `@example/core`. If the path contains `v2` (d), the team is `@example/core`. If the path starts with `sdk/tests/payments` (b), the team is `@example/quality`. Otherwise, if the filename ends with `.py` (f), the team is `@example/core`. Otherwise, the team is `@example/core`.**  

**Target label:** `@example/core`  
**Condition on public facts:** The presence of `generated` or `v2` maps to `core`, `sdk/tests/payments` maps to `quality`, and `.py` or default maps to `core`.  

**Predicted correctness:**  
- **`generated`/`v2`** → `core` (correct in all cross-feedback examples).  
- **`sdk/tests/payments`** → `quality` (correct in all cross-feedback examples).  
- **`.py`/default** → `core` (correct in all cross-feedback examples).  

**Key revisions:**  
1. **`generated`/`v2`** now map to `core`, not `sdk-tooling`/`core` as previously.  
2. **`sdk/tests/payments`** maps to `quality`, not `quality` (original condition was correct, but cross-feedback examples clarified that `quality` is the correct team for this path).  
3. **`.py`** and default both map to `core`, aligning with feedback where `core` was the correct team in cases where `generated`/`v2`/`sdk/tests/payments` did not apply.  

This rule set resolves contradictions in cross-feedback examples while prioritizing `generated`/`v2` and `sdk/tests/payments` as the primary conditions.

## CO06-003



The correct team for the path is determined by the first applicable condition, with condition **a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) taking precedence. However, the feedback indicates that even when **a** is met, the correct label may not be `@example/payments` if other directories (like `generated`, `v2`, or `models`) are present in the path. This suggests that **a** is not sufficient in all cases and must be evaluated in conjunction with other conditions.

### Revised Rule:
1. **Condition a**: If the path is under `sdk/src/payments/` or `sdk/tests/payments/` **and does not contain any of the directories** `generated`, `v2`, or `models`, then the team is `@example/payments`.  
2. **Condition c/d/e**: If the path contains `generated`, `v2`, or `models` (regardless of depth), check these conditions. If any apply, the team is determined by the first applicable condition.  
3. **Default**: If none of the above, the team is `@example/core`.

### Key Adjustments:
- **Condition a** is only valid when the path is under `sdk/src/payments/` or `sdk/tests/payments/` **and does not contain** `generated`, `v2`, or `models`.  
- **Conditions c/d/e** override **a** when other directories are present.  
- The default `@example/core` is applied when no other conditions are met, ensuring consistency with feedback.

### Predicted Correctness:
- The rule correctly identifies paths under `sdk/src/payments/` or `sdk/tests/payments/` **without** `generated`, `v2`, or `models` as `@example/payments`.  
- For paths with `generated`, `v2`, or `models`, the team is determined by those conditions.  
- The default `@example/core` is used when no conditions apply, aligning with cross-feedback examples.  

### Uncertainty:
- The exact override logic for `generated`, `v2`, or `models` remains unverified, as some cases may still require further analysis.  
- The cross-feedback example `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` (correct: `@example/core`) highlights that **a** is not always applicable, even when met. This suggests that **a** must be evaluated alongside other conditions.  

**Target Label**: `@example/payments` (if conditions a, c, d, or e apply).  
**Default**: `@example/core` (if none apply).  

This revised rule balances the original conditions with the feedback, ensuring accuracy for both in-bucket and cross-feedback examples.

## CO06-004



The correct team for a file path is determined by the following conditions, evaluated in order:

1. **If the path contains any of the directories `generated`, `v2`, or `models` (at any depth)**, the team is `@example/core`.  
   *Example: `sdk/src/orders/v1/custom/models/dispatch.py` → `@example/core` (due to `models`).*  

2. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`**, the team is `@example/payments`.  
   *Example: `sdk/src/payments/v2/generated/codecs/refund_codec.py` → `@example/payments`.*  

3. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
   *Example: `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` → `@example/quality`.*  

4. **Otherwise**, the team is `@example/sdk-tooling`.  
   *Example: A file in `sdk/src/orders/` without `generated`, `v2`, or `models` → `@example/sdk-tooling`.*  

### Target Label:  
`@example/core`  

### Condition on the Public Facts:  
- **Check for `generated`, `v2`, or `models` in the path first** (at any depth).  
- If none, check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- If none, check if the path starts with `sdk/tests/`.  
- Otherwise, default to `@example/sdk-tooling`.  

### Predicted Correctness:  
The revised rule aligns with the cross_feedback examples, where the presence of `generated`, `v2`, or `models` overrides the first two conditions. This resolves contradictions in the original rule, such as the `sdk/tests/payments/` path being incorrectly labeled as `@example/payments` when the correct team is `@example/quality` due to the `tests` prefix. The revised logic prioritizes `generated`, `v2`, or `models` first, then `payments` directories, then `tests`, and defaults to `sdk-tooling`.  

**Uncertainty**: The revised rule assumes that `generated`, `v2`, or `models` take precedence over `payments` directories, but this may not hold for all edge cases. Further testing is required to confirm consistency.

## CO06-005



The correct team for a file path is determined by the following conditions:  
- **If the path starts with `sdk/tests/` (b)**, the team is `@example/core`.  
- **If the path contains the directory `generated` (c)**, the team is `@example/core`.  
- **If the path is in the `payments` directory (a)**, the team is `@example/payments`.  
- **Otherwise**, the team defaults to `@example/core`.  

This rule prioritizes `tests` (b) and `generated` (c) as strong indicators of `@example/core`, while `payments` (a) explicitly maps to `@example/payments`. All other cases default to `@example/core`.  

**Testable Condition**:  
If the path starts with `sdk/tests/` (b) **or** contains `generated` (c), the team is `@example/core`. If the path is in `payments` (a), the team is `@example/payments`. Otherwise, the team is `@example/core`.  

**Rejection**: This rule excludes `@example/core` only when the path is in `payments` (a) and no other conditions apply.

## CO06-006



The revised skill is as follows:

**Target Label**: `@example/payments`  
**Condition**: If the path starts with `sdk/tests/payments/` **and does not contain** a directory component `generated`, or the directory immediately after `sdk/src/` is `payments` **and does not contain** `generated`, or any directory component is `v2` **and does not contain** `generated`, then the team is `@example/payments`. Otherwise, the team is `@example/core`.

**Predicted Correctness**:  
- The rule aligns with the in_bucket records (4 consistent cases) and resolves the counterexamples by explicitly excluding paths containing `generated` in any directory.  
- The presence of `generated` invalidates the `v2`, `tests/payments`, and `payments` conditions, ensuring only paths without `generated` in their directory structure are classified under `@example/payments`.  

**Key Adjustments**:  
- **Generated directories** override the original conditions, ensuring paths like `sdk/src/orders/v2/generated/...` or `sdk/tests/payments/v1/generated/...` are classified as `@example/core`.  
- **v2** is only valid if not nested within `generated`, resolving the counterexample where `v2` in `generated` incorrectly triggered `@example/payments`.  

This revised rule avoids false positives from `generated` directories while preserving the original logic for valid `v2`, `tests/payments`, and `payments` paths.

## CO06-007



The revised skill is determined by evaluating the path's directory structure and filename, with the following conditions:

1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If the directory after `sdk/src/` is `payments`**, the team is `@example/payments`.  
3. **If the filename ends with `.py`**, the team is `@example/core`.  
4. **Otherwise**, the team defaults to `@example/core`.  

**Target Label**: `@example/quality` (based on the in_bucket record's expected correctness).  
**Condition**: The path starts with `sdk/tests/`.  
**Predicted Correctness**: True (as the in_bucket record confirms this label is correct for the input path).  

**Key Adjustments**:  
- The original condition checking for `v2` in the directory structure is **invalid**, as evidenced by cross_feedback examples where `v2` does not reliably assign the `@example/sdk-tooling` team.  
- The path starting with `sdk/tests/` is prioritized over other conditions, as it consistently assigns the `@example/quality` team in cross_feedback cases.  
- The directory after `sdk/src/` being `payments` is no longer a condition, as it conflicts with the in_bucket example's expected correctness.  
- The filename ending with `.py` is now a fallback condition, but the in_bucket example shows that this is not always reliable.  

**Uncertainty**: The in_bucket example's expected correctness for `@example/quality` remains unexplained, as the path does not meet any of the revised conditions. This suggests that the skill may require further refinement to handle such edge cases.
