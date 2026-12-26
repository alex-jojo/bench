# L1 Skill Library

## CO09-001



**Skill:**  
If a file path contains both `generated` and `models` directories (conditions **c AND e**), assign it to **@example/sdk-tooling**, as these directories indicate auto-generated model code typically managed by SDK tooling teams. If the path starts with `sdk/tests/` (condition **b**) and includes `v2` or `models` (conditions **d OR e**), also assign to **@example/sdk-tooling**, as test infrastructure for versioned or model-related components falls under tooling. Otherwise, default to **@example/core** unless the path explicitly belongs to `payments` (condition **a**), which maps to **@example/payments**.  

**Testable Condition:**  
If **c AND e** are true, the correct label is **@example/sdk-tooling**. If **b AND (d OR e)** are true, the correct label is **@example/sdk-tooling**. If **a** is true, the correct label is **@example/payments**. Otherwise, default to **@example/core**.  

**Counterexample Check:**  
- A path like `sdk/src/payments/models/file.py` would satisfy **a** (directory after `sdk/src/` is `payments`) and thus map to **@example/payments**, not tooling.  
- A path like `sdk/tests/other/models/file.py` would trigger **b AND e**, mapping to **@example/sdk-tooling** even without `v2`.  
- A path without `generated`, `models`, or `payments` (e.g., `sdk/src/utils/file.py`) would default to **@example/core**.

## CO09-002



**Revised Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is **not** `payments` (i.e., **a is false**), then the label `@example/payments` is **incorrect**. This applies regardless of whether the path starts with `sdk/tests/` (b is true) or `sdk/src/` (b is false).  

**Target Label:** `@example/payments`  
**Condition:** When the directory immediately after `sdk/src/` or `sdk/tests/` is **not** `payments` (a is false), the label `@example/payments` is **not** the correct team.  
**Predicted Correctness:** False (as observed in all in_bucket records where this condition held).  

**Uncertainty:**  
- The correct team for files where a is false (e.g., `orders`, `v1`, `v2`, `models`, etc.) is not explicitly determined in the provided data.  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` directories) may influence team assignment but are not evaluated in this rule.  

**Key Insight:**  
The in_bucket examples show that `@example/payments` is consistently incorrect when the module is not `payments`, regardless of whether the file is in `src` or `tests`. This suggests that the primary determinant is the module name (`a`), not the directory depth or other path components.

## CO09-003



**Revised Skill:**  
The correct label is **`@example/payments`** if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition `a`). This rule is **primarily valid** based on the observed data, but **one counterexample** exists where a path satisfying `a` (e.g., `sdk/tests/payments/v1/custom/codecs/...`) was correctly labeled `@example/core`, suggesting exceptions not fully explained by the current conditions.  

**Target Label:** `@example/payments`  
**Condition:** When condition `a` is true (path starts with `sdk/src/payments/` or `sdk/tests/payments/`), the label is `@example/payments` **unless unobserved exceptions apply** (e.g., subdirectories like `custom`, `codecs`, or file extensions like `.test.ts`).  

**Predicted Correctness:**  
- For paths satisfying `a`, the label is **likely `@example/payments`** (supported by most in_bucket records).  
- The **counterexample** (`sdk/tests/payments/v1/custom/codecs/...`) indicates **uncertainty** in edge cases involving nested directories or specific file types.  

**Uncertainty:**  
The counterexample highlights an unexplained exception to the rule. Without additional conditions (e.g., subdirectory names, file extensions, or explicit overrides), the revised rule cannot resolve such cases. The default behavior remains tied to condition `a`, but its universality is **not guaranteed**.

## CO09-004



The skill determines the team label based on path structure and file type:  
1. **@example/payments** if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).  
2. **@example/quality** if the path starts with `sdk/tests/` (condition b).  
3. **@example/sdk-tooling** if the path contains `generated`, `v2`, or `models` in any directory **and** ends with `.py` (conditions c, d, e, and f).  
4. **@example/core** as the default for all other cases.  

**Testable condition**:  
If a file ends with `.py` and contains any of `generated`, `v2`, or `models` in its path, label it `@example/sdk-tooling`. Otherwise, apply the above hierarchy.  

**Counterexample**:  
A `.py` file in `sdk/src/orders/v1/...` (no `generated`, `v2`, or `models`) should default to `@example/core`, not `@example/sdk-tooling`.

## CO09-005



**Revised Skill:**  
The target label is determined by evaluating the following conditions in order:  

1. **If the path starts with `sdk/tests/` (condition b)** and the directory immediately after `sdk/tests/` is `payments` (condition a), label `@example/core`.  
2. **Else if the path starts with `sdk/tests/` (condition b)**, label `@example/quality`.  
3. **If the path contains `generated`, `v2`, or `models` (c, d, or e)** and the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), label `@example/payments`.  
4. **If the path contains `generated`, `v2`, or `models` (c, d, or e)** and the directory immediately after `sdk/src/` or `sdk/tests/` is **not** `payments`, label `@example/sdk-tooling`.  
5. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)** and the filename ends with `.py` (condition f), label `@example/payments`.  
6. **Otherwise**, label `@example/core`.  

**Predicted Correctness:**  
- The rule aligns with in_bucket examples like `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` (correctly labeled `@example/core`) and `sdk/src/payments/v1/generated/models/...` (correctly labeled `@example/payments`).  
- It addresses counterexamples such as `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` (correctly labeled `@example/payments`) and `sdk/src/orders/v2/generated/models/...` (correctly labeled `@example/sdk-tooling`).  
- **Uncertainty remains** for cases like `sdk/src/orders/v2/custom/models/dispatch.py` (labeled `@example/sdk-tooling` by the rule but `@example/core` in the in_bucket example), indicating potential edge cases where the rule may not fully capture team ownership logic.  

**Target Label:**  
The label depends on whether the path starts with `sdk/tests/` (priority to `@example/quality` or `@example/core`), contains `generated`, `v2`, or `models` (priority to `@example/sdk-tooling` or `@example/payments`), and whether the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (priority to `@example/payments` or `@example/core`). Default is `@example/core`.

## CO09-006



**Reusable Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, the file is owned by the **@example/payments** team. This is determined by checking whether the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**). Other factors like `generated`, `v2`, or `models` in deeper directories do not override this rule, as condition **a** takes precedence.  

**Testable Condition:**  
If a path starts with `sdk/src/payments` or `sdk/tests/payments`, and the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, then the correct label is **@example/payments**. Rejection of this rule would only apply if the path does **not** start with `sdk/src/payments` or `sdk/tests/payments`.

## CO09-007



**Revised Skill:**  
If a file path starts with `sdk/src/` or `sdk/tests/` and the **immediate next directory** is `payments` (condition a), the correct label is `@example/payments`. Otherwise, if the path starts with `sdk/tests/` (condition b) **and** contains both `generated` (c) **and** `models` (e) in its directory structure, the label is `@example/quality`. All other cases default to other labels.  

**Target Label:** `@example/payments` (when condition a is true) or `@example/quality` (when condition b AND c AND e are true).  

**Predicted Correctness:**  
- For paths satisfying **a**, label is `@example/payments` (True).  
- For paths satisfying **b AND c AND e** but **not a**, label is `@example/quality` (True).  
- For paths not meeting these conditions, the label is **not** `@example/quality` (False).  

**Counterexample Check:**  
- A path like `sdk/tests/payments/v2/generated/models/test_refund.py` triggers **a** (immediate `payments` directory), so it should be labeled `@example/payments` (not `@example/quality`).  
- A path like `sdk/tests/orders/v2/generated/models/dispatch.test.ts` meets **b, c, e** but **not a**, so it should be labeled `@example/quality`.  

**Uncertainty:**  
The default label for unclassified paths remains unspecified (e.g., `@example/sdk-tooling` or `@example/core`).

## CO09-008



**Revised Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), assign to `@example/payments`. Otherwise, if the path contains `generated` (condition c), assign to `@example/sdk-tooling`. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`. All else default to `@example/core`.  

**Target Label:** `@example/sdk-tooling` (from in_bucket records).  

**Condition on Public Facts:**  
1. **Condition a** takes precedence: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. If yes, assign to `@example/payments`.  
2. **Condition c** applies if no `payments` directory is found immediately after `sdk/src/` or `sdk/tests/`, and the path contains `generated` (at any depth). Assign to `@example/sdk-tooling`.  
3. **Condition b** applies if the path starts with `sdk/tests/` but no `generated` or `payments` condition is met. Assign to `@example/quality`.  
4. **Default** to `@example/core` for all other cases.  

**Predicted Correctness:**  
- Paths with `generated` (e.g., `sdk/src/orders/v1/generated/...`) → `@example/sdk-tooling` (correct).  
- Paths under `sdk/tests/` without `generated` or `payments` (e.g., `sdk/tests/orders/v2/...`) → `@example/quality` (correct).  
- Paths with `payments` in the immediate directory after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/v2/...`) → `@example/payments` (correct).  
- All other paths → `@example/core` (e.g., `sdk/src/orders/v1/...`).  

**Uncertainty:**  
- The rule assumes `payments` in the immediate directory after `sdk/src/` or `sdk/tests/` always maps to `@example/payments`, but counterexamples (e.g., `sdk/tests/payments/v1/...` labeled as `@example/core`) suggest this may not hold universally. Further data is needed to resolve conflicts between `payments` and other conditions.
