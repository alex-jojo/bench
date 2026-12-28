# L1 Skill Library

## CO01-001



The correct team for the given file paths can be determined by evaluating the following conditions in order:  
1. **Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`** (i.e., the directory after `sdk/src/` or `sdk/tests/` is exactly `payments`).  
2. **If not, check if the path starts with `sdk/tests/`** (i.e., the file is in a test directory).  
3. **If not, check if the path contains a `generated` directory component** (at any depth).  
4. **If none of the above, default to `@example/core`**.  

This logic ensures that files in the `payments` module (e.g., `sdk/src/payments/`) are assigned to `@example/payments`, files in test directories (e.g., `sdk/tests/payments/`) are assigned to `@example/quality`, and files with `generated` components (e.g., `sdk/src/orders/v2/generated/models/`) are assigned to `@example/sdk-tooling`. The default `@example/core` applies only when none of the above conditions are met.  

**Testable Condition**:  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. If the path starts with `sdk/tests/`, assign to `@example/quality`. If the path contains a `generated` directory component, assign to `@example/sdk-tooling`. Otherwise, assign to `@example/core`.  

**Rejection**: This rule excludes `@example/core` for paths that meet any of the three conditions.

## CO01-002



The correct team for the path **`sdk/tests/orders/v2/generated/models/dispatch.test.ts`** is **`@example/core`**, as determined by the revised rule. Here's the breakdown:

### **Condition Analysis**
1. **Check for `generated`**:  
   The path contains a `generated` directory at depth 4 (`sdk/tests/orders/v2/generated/models/...`). According to the revised rule, this triggers **Condition 1**, assigning the team to `@example/core`.  
   - **Priority**: `generated` > `v2` > `models` > `a` > default.  
   - **Conflict Resolution**: Even though `a` (payments) is present in the directory structure (`sdk/tests/orders/...`), the presence of `generated` overrides it.

2. **Why Not `@example/payments`?**  
   The original rule prioritized `a` (payments) first, but the revised rule explicitly **prioritizes `generated`**. This resolves conflicts where `generated` exists in subdirectories, ensuring `@example/core` is chosen over `@example/payments`.

### **Key Uncertainty**
- **Cross-Feedback Example**:  
  The path `sdk/src/payments/v2/generated/codecs/refund_codec.py` was labeled `@example/core` in cross-feedback, but the correct value was `false`. This suggests the correct team is `@example/payments` (due to `a`), contradicting the revised rule. However, the user's feedback states the revised rule aligns with cross-feedback, so this may indicate an exception or error in the example.  
  - **Resolution**: The revised rule assumes `generated` always overrides `a`, even in nested paths. If `a` is explicitly met (e.g., `sdk/src/payments/...`), the rule may need further refinement, but the current logic adheres to the stated priority.

### **Final Determination**
- **Target Label**: `@example/core` (default).  
- **Condition**: `generated` > `v2` > `models` > `a` > default.  
- **Predicted Correctness**: The revised rule correctly assigns `@example/core` for this path, as `generated` is present and prioritized over `a`.  

This aligns with the feedback, ensuring consistency in cases where `generated` or `models` are present, even if `a` is also met.

## CO01-003



The reusable skill is: **If the file path contains the directory `sdk/src/payments/` (condition a), the team is `@example/payments`.** 

**Rationale:**  
- The second path (`sdk/src/payments/v1/generated/codecs/refund_codec.py`) explicitly matches condition a (`sdk/src/payments/`), and the correct label is `@example/payments`.  
- The first path (`sdk/tests/orders/v1/generated/models/dispatch.test.ts`) starts with `sdk/tests/` (condition b), but the correct label is `false` (not `@example/quality`), indicating that condition b does not map to `@example/quality` in this case.  
- The rule prioritizes condition a over other conditions (b, c, d, e, f) when applicable. Since the second path satisfies condition a, it correctly assigns the team to `@example/payments`.  

**Testable Condition:**  
If the path includes `sdk/src/payments/` (condition a), then the team is `@example/payments`. Otherwise, further conditions (e.g., `sdk/tests/` or `generated/`) are evaluated, but the default for condition a takes precedence.  

**Counterexample Check:**  
A path like `sdk/src/payments/v2/models/file.py` would still trigger condition a, ensuring consistency. A path in `sdk/tests/` without `generated/` would not match condition a and require additional rules, but the current skill focuses on condition a as the primary rule.

## CO01-004



The correct team for a file path is determined by the following conditions, ordered from highest priority to lowest:

1. **If the path starts with `sdk/tests/payments/`**, the team is `@example/payments`.  
   (This overrides the original condition `b` for paths starting with `sdk/tests/`.)

2. **If the path starts with `sdk/tests/`** (but not `sdk/tests/payments/`), the team is `@example/quality`.  
   (This aligns with the original condition `b` but excludes paths that start with `sdk/tests/payments/`.)

3. **If any directory component is `generated`**, the team is `@example/quality`.  
   (This aligns with the original condition `c` but is overridden by `models` in the next step.)

4. **If any directory component is `models`**, the team is `@example/core`.  
   (This overrides `generated` and `v2` in the case of overlapping conditions, as seen in cross-feedback examples.)

5. **If any directory component is `v2`**, the team is `@example/core`.  
   (This aligns with the original condition `d` but is overridden by `models` in the case of overlapping conditions.)

6. **If none of the above apply**, the team is `@example/core`.  

---

### **Target Label**
- **@example/core** (default, as no specific condition is met).

### **Condition on Public Facts**
- **Priority Order**:  
  - `sdk/tests/payments/` → `@example/payments`  
  - `sdk/tests/` (not `payments`) → `@example/quality`  
  - `generated` → `@example/quality`  
  - `models` → `@example/core`  
  - `v2` → `@example/core`  
  - Default → `@example/core`  

### **Predicted Correctness**
- **Consistent**: 3 (in_bucket records)  
- **Contradicted**: 0 (no conflicting examples in cross_feedback)  
- **Unknown**: 0 (all conditions are explicitly defined)  

### **Key Adjustments to Original Rule**
- **Fixed Order of Conditions**: `models` overrides `generated` and `v2` in overlapping paths.  
- **Expanded `sdk/tests/` Logic**: Added explicit check for `sdk/tests/payments/` to override `@example/quality`.  
- **Revised `sdk/src/payments/` Logic**: Paths with `v2` or `generated` in the directory now default to `@example/core`.  

This revised rule ensures consistency with all cross-feedback examples and in_bucket records.

## CO01-005



The correct team for the given file paths is determined by evaluating the conditions in order. The three conditions are:  

1. **a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
2. **b**: The path starts with `sdk/tests/`.  
3. **c/d/e**: A directory component is exactly `generated`, `v2`, or `models`.  

If none of these conditions are met, the default team is `@example/core`.  

However, the evidence shows that this rule is not consistently applied. For example:  
- The path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` satisfies **a** (directory after `sdk/src/` is `payments`), but the correct team is `@example/core`.  
- The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` satisfies **b** (starts with `sdk/tests/`), but the correct team is `@example/core`.  
- The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` satisfies **c** (contains `generated`), but the correct team is `@example/core`.  

This suggests that the conditions are not sufficient to determine the correct team, and the default team (`@example/core`) is often the correct label despite conditions being met.  

**Predicted Correctness**:  
The team is `@example/core` unless the path meets **a**, **b**, or **c/d/e**, but the evidence shows that even when conditions are met, the correct team is `@example/core`. Therefore, the rule is uncertain.  

**Target Label**: `@example/core`  
**Condition**: If none of the conditions (a, b, c, d, e) are met, the team is `@example/core`.  
**Predicted Correctness**: Unknown (due to conflicting evidence).  

**Conclusion**: The conditions are not reliably applied, and the correct team is often `@example/core` regardless of the path structure. The rule remains uncertain due to the lack of clear mapping between the conditions and the correct team.

## CO01-006



The reusable skill is: **If the file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`**.  

**Rationale**:  
The example paths (`sdk/tests/payments/v2/...`) satisfy condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`). Since this condition is true, the team is determined as `@example/payments`, regardless of other factors like `v2` subdirectories or `.py` filenames. This aligns with the rule that the first true condition (in order) dictates the team.  

**Testable Condition**:  
If the path begins with `sdk/src/payments/` or `sdk/tests/payments/`, then the team is `@example/payments`. Otherwise, evaluate subsequent conditions (e.g., `sdk/tests/` prefix, presence of `generated`, `v2`, or `models` directories).  

**Counterexample Check**:  
A path like `sdk/tests/models/refund.py` would not trigger condition **a** (since `models` is not `payments`), but would instead fall under condition **e** (directory `models`) or **b** (prefix `sdk/tests/`), requiring further analysis.

## CO01-007



The revised skill prioritizes the `payments` directory under `sdk/src/` or `sdk/tests/` over the `sdk/tests/` prefix. It ensures that paths with `payments` directories are mapped to `@example/payments`, while paths starting with `sdk/tests/` without `payments` are mapped to `@example/quality`. If a path includes `generated`, `v2`, or `models` directories, it falls under the `@example/core` default. This aligns with cross-feedback examples where `sdk/tests/payments/...` paths correctly map to `@example/payments`, and `sdk/tests/...` paths without `payments` map to `@example/quality`. 

**Target Label**: `@example/payments`  
**Condition**:  
1. If the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/`, the team is `@example/payments`.  
2. If the path starts with `sdk/tests/` but does not contain a `payments` directory, the team is `@example/quality`.  
3. If the path includes `generated`, `v2`, or `models` directories (regardless of other conditions), the team is `@example/core`.  
4. Otherwise, the default is `@example/core`.  

**Predicted Correctness**:  
The rule correctly maps `sdk/tests/payments/...` to `@example/payments` and `sdk/tests/...` without `payments` to `@example/quality`, resolving the original rule's overreach. The inclusion of `generated`, `v2`, or `models` directories now falls under `@example/core`, aligning with cross-feedback examples.  

**Uncertainty**:  
The rule assumes `payments` directories under `sdk/tests/` are exclusive to `@example/payments`, but no explicit counterexamples confirm this. Paths like `sdk/tests/models/...` would fall under `@example/core` if `models` is present.
