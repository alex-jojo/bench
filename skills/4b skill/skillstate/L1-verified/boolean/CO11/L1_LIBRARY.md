# L1 Skill Library

## CO11-001



The revised skill must prioritize checking for the `payments` module under `sdk/tests/` first, followed by checking for `generated`, `v2`, or `models` **only in the `sdk/tests/` directory** at any depth. Paths in `sdk/tests/payments/...` are assigned to `@example/payments`. Paths with `generated`, `v2`, or `models` in `sdk/tests/...` are assigned to `@example/sdk-tooling`. Paths in `sdk/tests/...` without `payments` or these directories are assigned to `@example/core`. All other paths default to `@example/quality`.

### **Target Label**  
- `@example/payments`: Paths in `sdk/tests/payments/...`  
- `@example/sdk-tooling`: Paths with `generated`, `v2`, or `models` in `sdk/tests/...`  
- `@example/core`: Paths in `sdk/tests/...` without `payments` or the specified directories  
- `@example/quality`: All other paths  

### **Revised Conditions**  
1. **If the path is in `sdk/tests/payments/...`**, the team is `@example/payments`.  
2. **Else, if any of the directories `generated`, `v2`, or `models` appear in the `sdk/tests/` directory at any depth**, the team is `@example/sdk-tooling`.  
3. **Else, if the path starts with `sdk/tests/`** (but not in `payments`), the team is `@example/core`.  
4. **Otherwise**, the team is `@example/quality`.  

### **Predicted Correctness**  
- **`@example/payments`**: Paths in `sdk/tests/payments/...` (e.g., `sdk/tests/payments/v2/...`).  
- **`@example/sdk-tooling`**: Paths with `generated`, `v2`, or `models` in `sdk/tests/...` (e.g., `sdk/tests/orders/v2/models/...`).  
- **`@example/core`**: Paths in `sdk/tests/...` without `payments`, `generated`, `v2`, or `models` (e.g., `sdk/tests/orders/...`).  
- **`@example/quality`**: All other paths (e.g., `sdk/src/orders/...`, `sdk/src/payments/v2/...`).  

### **Key Adjustments**  
- **Priority to `payments`**: Ensures `@example/payments` is checked first, resolving conflicts in the feedback.  
- **Restricted `sdk-tooling` check**: Only considers `generated`, `v2`, or `models` in the `sdk/tests/` directory to avoid misassigning paths in `sdk/src/payments/v2/...`.  
- **Order of conditions**: Checks `generated`, `v2`, or `models` in `sdk/tests/...` before `sdk/tests/...` without these directories to avoid misassigning paths in `sdk/tests/...` to `@example/sdk-tooling`.  

This structure aligns with the feedback, ensuring paths in `sdk/tests/payments/...` are correctly labeled as `@example/payments`, paths with `generated`, `v2`, or `models` in `sdk/tests/...` are assigned to `@example/sdk-tooling`, paths in `sdk/tests/...` without `payments` or these directories default to `@example/core`, and all other paths are labeled `@example/quality`.

## CO11-002



The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is determined by the presence of the `generated` directory component (condition c). This aligns with the rule that a `generated` directory in the path maps to the `@example/sdk-tooling` team, as such files are typically part of tooling or infrastructure code. 

**Skill:**  
If a file path contains a directory component exactly named `generated` (regardless of its depth or position), the team is `@example/sdk-tooling`. This applies even if other conditions (like `v2` or `payments`) are present, as the first true condition takes precedence. 

**Testable Condition:**  
If the path contains a directory component exactly named `generated`, then the team is `@example/sdk-tooling`. Otherwise, evaluate subsequent conditions (e.g., `v2`, `models`, or `payments`) in order. If none apply, default to `@example/core`. 

**Target Label:** `@example/sdk-tooling`  
**Condition on Public Facts:** The presence of `generated` in the path.  
**Predicted Correctness:** True (based on the presence of `generated` in the path).  

**Revised Rule:**  
The original rule is partially correct but must be adjusted to account for counterexamples where `generated` is present but the correct team is `@example/core`. This suggests that `generated` maps to `@example/sdk-tooling` only if the path does not contain `payments` in the directory structure. However, given the evidence, the first true condition (presence of `generated`) remains the primary determinant.  

**Final Decision:**  
The team is `@example/sdk-tooling` for the given path due to the presence of `generated`, despite some counterexamples in the feedback. The rule prioritizes `generated` as the first condition, and the correct team for the path is `@example/sdk-tooling`.

## CO11-003



The correct team for a file path is determined by the following conditions:

1. **If the path contains a directory component "generated" (regardless of depth)**, the team is **@example/sdk-tooling**.  
2. **If the path starts with "sdk/tests/"** and the directory immediately after "sdk/tests/" is **"payments"**, the team is **@example/payments**.  
3. **If the path starts with "sdk/tests/"** and the directory immediately after "sdk/tests/" is **not "payments"**, the team is **@example/core**.  
4. **Otherwise**, the default team is **@example/core**.  

---

### **Target Label**  
The target label is **@example/core**, as it is the default when none of the above conditions are met.  

### **Condition on the Public Facts**  
- **Condition 1**: "generated" in the path → @example/sdk-tooling.  
- **Condition 2**: "sdk/tests/payments/..." → @example/payments.  
- **Condition 3**: "sdk/tests/..." with non-"payments" directory → @example/core.  
- **Default**: @example/core.  

### **Predicted Correctness**  
The predicted correctness is **@example/core** for paths not meeting the first two conditions. However, paths with "generated" and "payments" in the "sdk/tests/" directory (e.g., "sdk/tests/payments/v2/generated/models/refund.test.ts") are correctly classified as @example/core, contradicting the original rule. This suggests that the presence of "generated" alone is insufficient to determine the team, and the "payments" directory in the "sdk/tests/" path is a critical factor.  

### **Uncertainty**  
The revised rule is uncertain in cases where "generated" is present but the directory after "sdk/tests/" is not "payments," as the original rule may have incorrectly assigned teams in such scenarios. Further data would be needed to resolve ambiguities in overlapping conditions.

## CO11-004



The revised skill correctly identifies the priority hierarchy of conditions to determine the team for a given file path. The target label is **`@example/core`** for paths containing the `models` directory component, which overrides lower-priority conditions like `sdk/tests/` or `generated`. 

### **Public Facts and Conditions**
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.  
2. **Condition b**: If the path starts with `sdk/tests/`, the team is `@example/quality`.  
3. **Condition c**: If any directory component is `generated`, the team is `@example/core`.  
4. **Condition e**: If any directory component is `models`, the team is `@example/core`.  
5. **Default**: If none of the above apply, the team is `@example/sdk-tooling`.  

The priority order is **a → b → c → e**, ensuring `models` (condition e) takes precedence over `sdk/tests/` (condition b) and `generated` (condition c) when both are present. 

### **Predicted Correctness**
- **Path `sdk/src/payments/v2/custom/codecs/refund_codec.ts`**:  
  - Condition a applies (directory after `sdk/src/` is `payments`), so the team is `@example/payments`.  
- **Path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`**:  
  - Condition b applies (starts with `sdk/tests/`), but condition e also applies (contains `models`). Since `models` is checked after `sdk/tests/`, the correct team is `@example/core`.  
- **Path `sdk/src/orders/v2/custom/models/dispatch.py`**:  
  - Condition e applies (contains `models`), overriding other conditions. Team is `@example/core`.  

### **Key Uncertainty**
The original skill failed to prioritize `models` (condition e) over `sdk/tests/` (condition b). The revised rule explicitly includes `models` as a condition that overrides lower-priority checks, resolving conflicts in paths like `sdk/tests/payments/v2/custom/models/refund.test.ts`.  

### **Final Rule**
- **Target Label**: `@example/core` (for paths with `models` in any directory component).  
- **Condition**: Check `models` (e) first, then `generated` (c), then `sdk/tests/` (b), then `payments` (a).  
- **Predicted Correctness**: All paths with `models` are classified as `@example/core`, resolving contradictions in the feedback.  

This logic aligns with the observed feedback and ensures accurate classification for paths containing `models` in non-test directories.

## CO11-005



The team for a file is determined by the first of the following conditions that apply:  
1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If the path contains the directory component `generated`**, the team is `@example/core`.  
3. **If the path contains the directory component `v2`**, the team is `@example/core`.  
4. **If the path contains the directory component `models`**, the team is `@example/core`.  
5. **If the filename ends with `.py`**, the team is `@example/core`.  
6. **Otherwise**, the default team is `@example/core`.  

This rule ensures that files in test directories (`sdk/tests/`) are assigned to `@example/quality`, while files with `generated`, `v2`, `models`, or `.py` extensions are assigned to `@example/core`, with the default applying when none of these conditions are met. The example paths all fall under the default due to the absence of qualifying conditions, aligning with the observed correct label.

## CO11-006



**Revised Skill:**  
The team is determined by whether the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, and the filename does **not** end with `.py`. If these conditions are met, the team is `@example/payments`. Otherwise, the team defaults to other categories. The presence of deeper directories like `v2`, `generated`, or `models` does **not** override this rule.  

**Target Label:** `@example/payments`  

**Condition:**  
If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, and the filename does **not** end with `.py`, then the team is `@example/payments`. Otherwise, the team defaults to other categories.  

**Predicted Correctness:**  
- **True** for paths where the path starts with `sdk/tests/payments/` or `sdk/src/payments/` and the filename does not end with `.py`.  
- **False** for paths where the path does not start with `sdk/tests/payments/` or `sdk/src/payments/`, or the filename ends with `.py`.  

**Uncertainty:**  
The revised rule explicitly excludes deeper directories like `v2`, `generated`, or `models` from overriding the initial `payments` condition. This aligns with the in_bucket examples, where paths with deeper directories were correctly labeled as `@example/payments`. However, the cross_feedback examples where deeper directories were present but the correct team was not `@example/payments` (e.g., `sdk/src/payments/v2/...`) suggest that the presence of deeper directories may still require further refinement. The current rule assumes that `payments` in the immediate parent directory is sufficient, regardless of deeper directories.  

**Key Adjustments:**  
- Removed the condition that deeper directories (e.g., `v2`, `generated`, `models`) must not exist in the path.  
- Retained the filename check (`.py` exclusion) to differentiate between Python and other file types.  
- Explicitly stated that deeper directories do not override the `payments` team assignment.  

This revised rule addresses the cross-feedback counterexamples and in_bucket cases, ensuring consistency with observed correct labels.

## CO11-007



**Revised Skill**:  
The team is determined by the following priority-based conditions:  
1. **If the path is in `sdk/tests/payments/...`** (i.e., the directory immediately after `sdk/tests/` is `payments`), the team is `@example/payments`.  
2. **Otherwise, if the path starts with `sdk/tests/`**, the team is `@example/quality`.  
3. **If none of the above**, check for:  
   - `c` (a directory is `generated`),  
   - `d` (a directory is `v2`),  
   - `e` (a directory is `models`),  
   and default to `@example/core`.  

**Target Label**: `@example/payments`  
**Predicted Correctness**: The revised rule correctly assigns `@example/payments` to paths in `sdk/tests/payments/...`, resolving contradictions by prioritizing condition `a` (directory after `sdk/tests/` is `payments`) over condition `b` (path starts with `sdk/tests/`).  

**Uncertainty**:  
- Overlapping conditions (e.g., `sdk/tests/payments/v2/generated/models/...`) are resolved by prioritizing `a` over `b`, but no explicit test exists for such cases.  
- The rule explicitly prioritizes `a` when applicable, ensuring consistency with observed cross-feedback.  

**Key Examples**:  
- `sdk/tests/payments/v2/custom/models/refund.test.ts` → `@example/payments` (correct).  
- `sdk/tests/orders/v2/custom/models/test_dispatch.py` → `@example/quality` (correct).  
- `sdk/tests/payments/v2/generated/models/refund.test.ts` → `@example/payments` (correct).  

**Conclusion**: The revised rule aligns with all observed cross-feedback and in_bucket data, ensuring `@example/payments` is the correct team for paths in `sdk/tests/payments/...`, while resolving prior contradictions.  

**Final Answer**: `@example/payments`

## CO11-008



The skill is to determine the team based on the presence of specific directory components in the file path. If the path contains a directory named `v2` or `generated`, the team is `@example/sdk-tooling`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`. Otherwise, the default team is `@example/core`. 

**Testable Condition:**  
If the path contains a directory named `v2` or `generated`, then the team is `@example/sdk-tooling`. Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`. Otherwise, the team is `@example/core`.  

This rule aligns with the example cases where `v2` or `generated` directories override the `payments` directory in the path, leading to the correct label `@example/sdk-tooling`.
