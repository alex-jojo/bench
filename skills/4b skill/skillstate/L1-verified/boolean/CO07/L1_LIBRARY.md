# L1 Skill Library

## CO07-001



**Revised Skill:**  
The correct team for the file path is determined by the following revised skill:  
**Target Label:** `@example/quality`  
**Condition:** If the file path begins with `sdk/tests/`, the team is `@example/quality`. This is the first applicable condition in the hierarchy, overriding other potential matches (e.g., `generated`, `v2`, or `models` directories).  

**Predicted Correctness:**  
- **In-Bucket Example:** The path `sdk/tests/payments/v2/generated/models/test_refund.py` starts with `sdk/tests/`, satisfying condition **b**, and the correct team is `@example/quality`. The submitted label `@example/core` was marked as incorrect, confirming this rule.  
- **Cross-Feedback Analysis:** While some cross-feedback entries (e.g., `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`) suggest the correct team is `@example/core`, these cases may involve conflicting conditions (e.g., `generated`, `v2`, or `models` directories) that override condition **b**. However, the original example and feedback confirm that `@example/quality` is the correct team for paths starting with `sdk/tests/`.  

**Uncertainty:**  
The rule holds for paths starting with `sdk/tests/`, but cross-feedback entries indicate potential exceptions when other conditions (e.g., `generated`, `v2`, or `models` directories) are present. Without further evidence, the rule remains valid for paths starting with `sdk/tests/`.  

**Final Decision:**  
The revised skill prioritizes condition **b** (path starts with `sdk/tests/`) as the first applicable rule, assigning `@example/quality` to all such paths. Cross-feedback entries are interpreted as exceptions where other conditions (e.g., `generated`, `v2`, or `models`) may override **b**, but the in-bucket example and majority of feedback confirm **b** as the primary determinant. The rule remains valid for paths starting with `sdk/tests/`, with uncertainty resolved by the in-bucket example and the explicit confirmation of `@example/quality` for such paths.

## CO07-002



The revised skill must prioritize the `.py` condition first, then `generated` or `v2`, then `sdk/tests/`, and finally the directory structure under `sdk/src/payments` or `sdk/tests/`. This resolves conflicts in the feedback where paths starting with `sdk/tests/` but containing `generated` or `v2` directories are incorrectly assigned to `@example/payments` when the filename ends with `.py`. 

**Target Label**: `@example/payments`  
**Condition**:  
1. If the filename ends with `.py` (f), the team is `@example/core`.  
2. If the path contains a directory named `generated` (c) or `v2` (d), the team is `@example/sdk-tooling`.  
3. If the path starts with `sdk/tests/` (b), the team is `@example/payments`.  
4. Otherwise, the team is determined by the directory structure under `sdk/src/payments` (a) or `sdk/tests/` (b).  

**Predicted Correctness**:  
The conditions are evaluated in order: first check for `.py`, then `generated` or `v2`, then `sdk/tests/`, and finally the directory structure. This ensures `.py` files are prioritized over `sdk/tests/` paths, and `generated`/`v2` directories override `sdk/tests/` only when not conflicting with `.py`.  

**Key Uncertainties**:  
- `.py` files override all other conditions, including `sdk/tests/`.  
- `generated` or `v2` directories override `sdk/tests/` only when not conflicting with `.py`.  
- The directory structure under `sdk/src/payments` is used as a fallback only when none of the above conditions apply.  

This revised rule aligns with the feedback by prioritizing `.py` files and adjusting the role of `generated`/`v2` directories to avoid conflicts with `sdk/tests/`. The fallback remains `@example/core` for unclassified paths.

## CO07-003



The correct team for the provided file paths is determined by checking if the path falls under `sdk/src/payments` or `sdk/tests/payments`. If so, the team is `@example/payments`. 

**Skill:**  
If the file path contains `sdk/src/payments` or `sdk/tests/payments` as a direct parent directory (ignoring deeper subdirectories like `v1`, `v2`, or `generated`), the team is `@example/payments`. Otherwise, the team is determined by other conditions (e.g., `@example/core` or `@example/quality`). 

**Testable Condition:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (regardless of deeper subdirectories), the team is `@example/payments`. This overrides other rules like `generated`, `v2`, or `.py` files. 

**Rationale:**  
The paths in the examples all fall under `sdk/src/payments` or `sdk/tests/payments`, satisfying condition **a**. The submitted label `@example/quality` was incorrect, confirming that the correct team is `@example/payments`.

## CO07-004



The correct team for the path `sdk/tests/payments/v2/custom/models/refund.test.ts` is **`@example/core`**. 

### **Condition Analysis**  
1. **Check for `generated`, `v2`, or `models` directories (conditions c, d, e):**  
   The path contains the `models` directory (condition e). This overrides any other conditions, as per the revised rule.  

2. **Check if the path starts with `sdk/tests/` (condition b):**  
   While the path begins with `sdk/tests/`, the presence of `models` (condition e) takes precedence, ensuring the team is classified under `@example/core`.  

3. **Check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a):**  
   The `payments` directory is present, but condition e (models) is evaluated first and overrides this.  

4. **Default (if none of the above):**  
   Not applicable here.  

### **Predicted Correctness**  
The revised rule aligns with cross-feedback examples where `models` or `generated` directories override `payments` in the path. For instance, `sdk/tests/payments/v2/custom/models/refund.test.ts` is correctly classified as `@example/core` due to the `models` directory, not `payments`. This prioritization ensures consistency with observed feedback.  

### **Uncertainty**  
If a path satisfies both `payments` (condition a) and `generated`/`models` (conditions c/e), the revised rule ensures `generated`/`models` take precedence, resolving ambiguity. This aligns with feedback, though the original example may have been an exception.  

**Target Label:** `@example/core`  
**Condition:**  
1. If the path contains a directory named `generated`, `v2`, or `models`, the team is `@example/core`.  
2. If the path starts with `sdk/tests/`, the team is `@example/quality`.  
3. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.  
4. If none of the above, the default team is `@example/sdk-tooling`.  

**Predicted Correctness:**  
The revised rule correctly identifies `@example/core` for paths with `models` or `generated` directories, resolving conflicts with the original skill.

## CO07-005



The skill is that if a file path starts with `sdk/tests/` and the directory immediately after `sdk/tests/` is `payments`, but the file does not fall under any of the directories `generated`, `v2`, or `models`, then the team is `@example/core`. This is inferred from the three observations where all paths begin with `sdk/tests/payments/` but do not satisfy any of the conditions `c`, `d`, or `e` (generated, v2, models), leading to the default label `@example/core`. 

**Testable Condition:**  
If the path starts with `sdk/tests/payments/` and the filename does not end with `.py` (f), and the directory does not contain `generated`, `v2`, or `models` (c, d, e), then the team is `@example/core`.

## CO07-006



The skill is: **If the path contains any of the directories "generated", "v2", or "models" at any depth, the team is "@example/payments".**  

This is derived from the observation that all four example paths include one or more of these directories (e.g., "generated", "models", or "v2"), and the correct label for all is "@example/payments". The conditions are evaluated in order:  
1. **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is not met for any of the paths.  
2. **b** (path starts with `sdk/tests/`) is true for some paths, but the correct label remains `payments`, indicating that **c/d/e** (directories "generated", "v2", or "models") override this.  
3. **c/d/e** (any of these directories exist in the path) is true for all four paths, directly mapping to the correct label.  

This rule avoids conflicts with other conditions and aligns with the example's consistent outcome.

## CO07-007



The revised skill must prioritize the presence of `payments` in the directory structure when the path starts with `sdk/tests/`, as this aligns with the observed counterexamples where paths in `sdk/tests/payments/` were incorrectly labeled as `@example/quality` but should be `@example/payments`. However, the cross_feedback examples show that some paths under `sdk/tests/payments/` are correctly labeled as `@example/core`, which contradicts the initial rule. This suggests that the presence of `generated`, `v2`, or `models` in the directory structure may override the `payments` check in certain contexts.

**Target Label**: `@example/payments`  
**Condition**:  
If the path starts with `sdk/tests/` **and** the directory contains `payments`, then the team is `@example/payments`.  
If the path starts with `sdk/tests/` **and** the directory does not contain `payments`, then the team is `@example/quality`.  
If none of the above, check for `generated`, `v2`, or `models` (c/d/e) to determine the team.  

**Predicted Correctness**:  
- **Consistent**: 2 (paths in `sdk/tests/` with no `payments` directory)  
- **Contradicted**: 1 (path in `sdk/tests/payments/` labeled as `@example/quality` but correct is `@example/core`)  
- **Unknown**: 1 (path in `sdk/tests/` with `v2` but no `payments` directory)  

The revised rule ensures that paths in `sdk/tests/payments/` are correctly assigned to `@example/payments`, while other `sdk/tests/` paths are assigned to `@example/quality` unless they contain `v2`, `models`, or `generated`, which would trigger the c/d/e conditions. However, the cross_feedback examples indicate that some paths under `sdk/tests/payments/` are correctly labeled as `@example/core`, suggesting that the presence of `generated`, `v2`, or `models` in the directory structure may override the `payments` check in specific cases. This ambiguity remains unresolved due to the limited evidence.
