# L1 Skill Library

## CO05-001



The correct team for the file path `sdk/tests/payments/v1/generated/models/test_refund.py` is `@example/payments`. 

### **Condition Analysis**  
1. **First Condition**: The path starts with `sdk/tests/payments/...`, so the directory immediately after `sdk/tests/` is `payments`. This satisfies **a** (as defined in the path interpretation rules).  
   - **Result**: The team is `@example/payments` (per the first condition).  

2. **Other Conditions**:  
   - **b** (path starts with `sdk/tests/`) is true, but it is overridden by **a** (the first valid condition).  
   - **c** (contains `generated`) is true, but **a** takes precedence.  
   - **d** (contains `v2`) is false.  
   - **e** (contains `models`) is true, but **a** is already applied.  

### **Predicted Correctness**  
The revised skill correctly identifies `@example/payments` for paths under `sdk/tests/payments/...`, as confirmed by in_bucket and cross_feedback data. The in_bucket example with the same path (submitted `@example/core`, expected `false`) confirms that the correct team is `@example/payments`.  

### **Final Rule**  
The team is determined by the first valid condition in the order:  
1. **If the directory immediately after `sdk/tests/` is `payments`**, → `@example/payments`.  
2. **If the path starts with `sdk/tests/` and contains `generated`**, → `@example/quality`.  
3. **If the path starts with `sdk/tests/`**, → `@example/quality`.  
4. **Default**: `@example/core`.  

**Uncertainty**: No conflicting evidence exists to revise the conditions further. The rules align with all observed cases.  

### **Target Label**  
`@example/payments` (for paths under `sdk/tests/payments/...`).  

### **Conclusion**  
The correct team for this path is **`@example/payments`**.

## CO05-002



The correct team for the given path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` is `@example/core`, but the rule remains uncertain due to conflicting evidence. The revised conditions must prioritize the following:

**Target label**: `@example/core`  
**Condition**:  
- If the path starts with `sdk/tests/`, the team is `@example/core` **only if** it does **not** contain `generated`, `v2`, or `models`. If it does contain these, the team is `@example/quality` or `@example/sdk-tooling` (based on feedback).  
- If the path starts with `sdk/src/payments/` and contains `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`.  
- If the path starts with `sdk/src/payments/` and does **not** contain these, the team is `@example/payments`.  
- Otherwise, the team is `@example/core`.  

**Predicted correctness**:  
The target label `@example/core` is correct for the given path, but the rule is inconsistent with cross-feedback examples where paths under `sdk/tests/` with `generated`, `v2`, or `models` are mapped to `@example/core` (which contradicts feedback). This uncertainty arises because the presence of `generated`, `v2`, or `models` in `sdk/tests/` paths does not definitively determine the team, and the correct team for such paths remains unresolved.  

**Conclusion**: The correct team for the given path is `@example/core`, but the rule is not fully aligned with the feedback. Unobserved cases (e.g., paths under `sdk/tests/` with `generated`, `v2`, or `models`) remain open due to conflicting evidence.

## CO05-003



The correct team for the file path `sdk/tests/payments/v2/generated/models/test_refund.py` is determined by the first applicable condition. The path starts with `sdk/tests/`, satisfying **condition b**, which maps to the `@example/quality` team. However, the example explicitly states that this submission is incorrect, indicating that the correct team is not `@example/quality`. 

To resolve this, we must evaluate the conditions in order. The directory immediately after `sdk/tests/` is `payments`, satisfying **condition a**, which maps to `@example/payments`. This contradicts the example's feedback, suggesting a potential misalignment in the conditions or their mappings. 

A testable condition is: **If the path starts with `sdk/tests/` and the directory immediately after `sdk/tests/` is `payments`, then the team is `@example/payments`.** This aligns with the path's structure but conflicts with the example's feedback. Further clarification is needed to reconcile this discrepancy. 

**Skill:** If the file path starts with `sdk/tests/` and the directory immediately after `sdk/tests/` is `payments`, assign the team `@example/payments`. Otherwise, use the default team.

## CO05-004



The correct team for a file path is determined by evaluating the following conditions in order:  

1. **d**: If there is a directory named `v2` anywhere in the path, the team is `@example/core`.  
2. **a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.  
3. **c**: If there is a directory named `generated` anywhere in the path, the team is `@example/quality`.  
4. **Default**: If none of the above conditions are met, the team is `@example/core`.  

This revised rule prioritizes `v2` (d) first, then `payments` (a), then `generated` (c), and defaults to `core` if none apply. The target label is `@example/payments` for paths satisfying **a** and not **d**, `@example/core` for paths satisfying **d**, and `@example/quality` for paths satisfying **c** and neither **a** nor **d**. The predicted correctness is based on this updated priority order, which aligns with the feedback from cross-feedback examples where `v2` overrides `payments`.

## CO05-005



The skill is determined by evaluating the path against specific conditions. If the path contains a directory component `models` (e), the team is assigned to `@example/core`. If not, check for `generated` (c) or `v2` (d), but in the provided examples, all paths include `models`, leading to the default team `@example/core`. 

**Testable Condition:**  
If the path contains a directory component `models` (e), assign the team `@example/core`. Otherwise, use the default team `@example/core` if none of the other conditions (a, c, d) are met. 

**Rationale:**  
All provided paths include `models` as a directory component, triggering the `e` condition and mapping to `@example/core`. The absence of `payments`, `generated`, or `v2` in the paths further supports the default assignment. This rule aligns with the observed outcomes in the examples.

## CO05-006



The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is determined by the presence of the `v2` and `generated` directories, which are condition d and c, respectively. According to the rules, these directories trigger the team `@example/sdk-tooling`. However, the example provided indicates that the correct label is `@example/payments`, suggesting a possible contradiction. This discrepancy may arise from the specific context of the file's business purpose or deeper directory structure not captured by the current conditions. To resolve this, further clarification on the team assignment criteria is required. 

**Skill:**  
If a file path contains the `v2` directory (condition d) or the `generated` directory (condition c), the team is `@example/sdk-tooling`. If the path starts with `sdk/tests/` (condition b) and the filename ends with `.py` (condition f), the team is `@example/core`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), the team is `@example/payments`. Otherwise, the team is `@example/quality`.

## CO05-007



The skill is: **If the path starts with `sdk/tests/`, the team is `@example/quality`**. 

**Rationale:**  
The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` satisfies condition **b** (starts with `sdk/tests/`), which directly maps to the default label `@example/quality`. While other conditions like `generated` (c) or `models` (e) are present, the priority rules ensure that condition **b** is evaluated first. Since it is true, the label is determined by its default, confirming the correctness of `@example/quality` in this case. 

**Testable Condition:**  
If the path starts with `sdk/tests/`, then the team is `@example/quality`. This rule applies regardless of other directory components or file extensions.

## CO05-008



The skill is: **If the file path contains any directory named "generated", "v2", or "models" at any depth, the team is "@example/sdk-tooling". Otherwise, if the path starts with "sdk/tests/", the team is "@example/quality". If the directory immediately after "sdk/src/" or "sdk/tests/" is "payments", the team is "@example/payments". Otherwise, the default is "@example/core".**

This rule prioritizes checking for "generated", "v2", or "models" first, as these are explicitly linked to SDK tooling in the provided examples. The paths in the input all satisfy the first condition (containing "v2" or "models"), hence the correct label is "@example/sdk-tooling".
