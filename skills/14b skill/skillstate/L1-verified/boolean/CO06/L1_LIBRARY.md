# L1 Skill Library

## CO06-001



**Skill:**  
If the file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), assign `@example/payments`. Otherwise, if the path starts with `sdk/tests/` (condition b), assign `@example/core`. If any directory component is `generated`, `v2`, or `models` (conditions c, d, e), assign `@example/sdk-tooling`. Default to `@example/core` if none apply.  

**Testable Condition:**  
If a file path starts with `sdk/tests/` and the next directory is **not** `payments`, and contains no `generated`, `v2`, or `models` directories, label it `@example/core`. If it starts with `sdk/tests/payments/`, label it `@example/payments`. If any `generated`, `v2`, or `models` directories exist, label it `@example/sdk-tooling`.  

**Rejection Logic:**  
A submission of `@example/core` is incorrect if:  
1. The path starts with `sdk/tests/payments/` (condition a applies), or  
2. The path contains `generated`, `v2`, or `models` (conditions c/d/e override condition b).

## CO06-002



The skill determines team ownership based on path patterns:  
1. **@example/quality** if the path contains `payments` immediately after `sdk/src/` or `sdk/tests/` (condition a) **or** starts with `sdk/tests/` (condition b).  
2. **@example/sdk-tooling** if the path includes `generated`, `v2`, or `models` (conditions c, d, e).  
3. **@example/core** as the default.  

**Testable condition**:  
If a path has `payments` directly after `sdk/src/` or `sdk/tests/` (a) **or** starts with `sdk/tests/` (b), assign to `@example/quality`. If it contains `generated`, `v2`, or `models` (c, d, e), assign to `@example/sdk-tooling`. Otherwise, use `@example/core`.  

**Rejection rule**:  
If a submission labels a path with `@example/payments` when it falls under `@example/quality` (e.g., paths with `payments` in `sdk/tests/`), reject the label.

## CO06-003



**Revised Skill:**  
The target label is **@example/core**. The condition is evaluated in three ordered checks:  

1. **@example/payments** if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate directory after `sdk/src/` or `sdk/tests/` is exactly `payments`).  
2. **@example/quality** if the path starts with `sdk/tests/`, **does not** contain `payments` **anywhere**, and **does not** contain `generated`, `v2`, or `models` **anywhere** in the path.  
3. **@example/sdk-tooling** if the path **does not** start with `sdk/tests/` and contains `generated`, `v2`, or `models` **anywhere**, and ends with `.py`.  
Default to **@example/core** for all other cases.  

**Predicted Correctness:**  
- **@example/payments** applies to paths explicitly in `sdk/src/payments/` or `sdk/tests/payments/` (e.g., `sdk/src/payments/v2/models/refund.py`).  
- **@example/quality** applies to test-only paths not in `payments` and without `generated`, `v2`, or `models` (e.g., `sdk/tests/non-payments/test_file.py`).  
- **@example/sdk-tooling** applies to non-test paths with `generated`, `v2`, or `models` and `.py` files (e.g., `sdk/src/non-payments/v2/models/file.py`).  
- **@example/core** is the fallback for all other cases (e.g., `sdk/tests/non-payments/test_file.ts`, `sdk/src/payments/v2/custom/models/refund.py`).  

**Uncertainties:**  
- **Test paths with `generated`, `v2`, or `models`** (e.g., `sdk/tests/non-payments/v2/models/test_file.py`) are ambiguous. They may be mislabeled as **@example/core** (default) instead of **@example/sdk-tooling** (if the rule explicitly excluded test paths from the third condition).  
- **Non-test paths with `generated`, `v2`, or `models`** (e.g., `sdk/src/non-payments/v2/models/file.py`) are correctly labeled **@example/sdk-tooling** if they end with `.py`.  
- **Paths in `payments` directories** (e.g., `sdk/src/payments/v2/custom/models/refund.py`) are explicitly **@example/payments**, even if they contain `v2`, `models`, or other components.  

**Counterexample Check:**  
- `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` → **@example/core** (correct, as it is a test path, not in `payments`/`models`/`generated`/`v2`).  
- `sdk/src/non-payments/v2/models/file.py` → **@example/sdk-tooling** (correct, due to `v2`/`models` + `.py`).  
- `sdk/tests/non-payments/test_file.py` → **@example/quality** (correct, if no `generated`/`v2`/`models` in the path).  
- `sdk/src/payments/v2/custom/models/refund.py` → **@example/payments** (correct, despite counterexamples suggesting otherwise).  

**Key Adjustment:**  
The revised rule clarifies that **@example/sdk-tooling** applies **only to non-test paths** with `generated`, `v2`, or `models` and `.py` files. This resolves conflicts where test paths with such components were mislabeled as **@example/core** instead of **@example/sdk-tooling**.

## CO06-004



**Revised Skill:**  
The correct team is determined by the following conditions:  

1. **@example/payments** is assigned **only if** the path starts with `sdk/src/payments/` **and** does **not** contain `models`, `generated`, or `v2` in any directory.  
2. **@example/quality** is assigned if the path starts with `sdk/tests/`, contains a `models` directory (at any depth), and ends with `.py`.  
3. **@example/sdk-tooling** is assigned if the path contains `generated` or `v2` **and** does **not** start with `sdk/src/payments/` or `sdk/tests/payments/`, **and** the path ends with `.py` or contains `models` (at any depth).  
4. **@example/core** is the default for all other cases.  

**Key Adjustments from Evidence:**  
- Paths starting with `sdk/src/payments/` but containing `generated`, `v2`, or `models` are **not** assigned to `@example/payments` and instead default to `@example/core`.  
- Paths in `sdk/tests/` with `generated` or `v2` **must** also end with `.py` or contain `models` to be assigned to `@example/sdk-tooling`; otherwise, they default to `@example/core`.  
- The presence of `generated` or `v2` in `sdk/src/payments/` or `sdk/tests/payments/` does **not** override the `@example/payments` or `@example/core` assignment, respectively.  

**Unresolved Uncertainty:**  
- The assignment of `@example/payments` to paths **not** starting with `sdk/src/payments/` (e.g., `sdk/src/orders/...`) remains ambiguous, as feedback indicates such cases may be incorrectly labeled as `@example/payments`.  

**Target Label:**  
The correct label is determined by the revised conditions above.  

**Predicted Correctness:**  
- For paths in `sdk/src/payments/` without `models`, `generated`, or `v2`: **@example/payments**.  
- For paths in `sdk/tests/` with `models` and `.py`: **@example/quality**.  
- For paths with `generated` or `v2` (outside `sdk/src/payments/` or `sdk/tests/payments/`) and `.py`/`models`: **@example/sdk-tooling**.  
- All other cases: **@example/core**.  

**Note:** The feedback example where `sdk/src/orders/...` is labeled `@example/payments` contradicts the rules, suggesting either a data inconsistency or an unaccounted exception. This case remains unresolved.

## CO06-005



**Inferred Skill:**  
If a file path contains any of the directory components `generated`, `v2`, or `models` (conditions c, d, or e), the team is **@example/core**. If none of these are present, check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) for **@example/payments**. If not, paths starting with `sdk/tests/` (condition b) are **@example/quality**, with **@example/sdk-tooling** as the default.  

**Testable Condition:**  
If **any** of conditions c (generated), d (v2), or e (models) are true in the path, label the file **@example/core**. This overrides condition a (payments) and condition b (tests). If none of c, d, or e are met, apply the remaining conditions in order.  

**Example Validation:**  
In the provided case, all paths include `generated`, `models`, or `v2` (conditions c/e), so **@example/core** is correct, even for the `payments/`-based path. This aligns with the observed outcome.

## CO06-006



**Revised Skill:**  
The label `@example/payments` is assigned **if and only if** the path contains `payments` as the directory **immediately after** `sdk/src/` or `sdk/tests/` (condition **a**). This rule is **not** overridden by other conditions like `generated`, `models`, or file extensions (e.g., `.py`).  

**Target Label:** `@example/payments`  
**Condition on Public Facts:**  
- At least one input path must satisfy **a** (i.e., `payments` is the directory immediately after `sdk/src/` or `sdk/tests/`).  
- **No exceptions** are applied for `generated`, `models`, or other directory components.  

**Predicted Correctness:**  
- **True** for paths like `sdk/src/payments/...` or `sdk/tests/payments/...`.  
- **False** for paths in `orders`, `generated`, or `models` (e.g., `sdk/src/orders/...`, `sdk/tests/payments/v1/generated/...`).  

**Uncertainties:**  
- Some `in_bucket` records (e.g., `sdk/src/orders/...`) are labeled `@example/payments` despite not meeting condition **a**, which contradicts the rule. This suggests either data inconsistencies or additional unobserved conditions.  
- The presence of `generated` or `models` in paths (e.g., `sdk/tests/payments/v1/generated/...`) does **not** override condition **a**, but the `cross_feedback` shows such paths may be assigned to `@example/core` or `@example/quality`, indicating a need for further rules.  

**Conclusion:**  
The rule is **consistent** with paths that meet condition **a** but **inconsistent** with `in_bucket` records where `payments` is not the immediate subdirectory of `sdk/src/` or `sdk/tests/`. Additional conditions or exceptions may be required to resolve these conflicts.

## CO06-007



**Revised Skill:**  
Assign the label based on these conditions:  
1. **@example/quality** if the path is under `sdk/src/payments/` (not a test file) and contains `v2` or `models` at any depth.  
2. **@example/payments** if the path is under `sdk/src/payments/` (not a test file) and does **not** contain `v2` or `models`.  
3. **@example/sdk-tooling** if the file ends with `.py` and contains `generated` at any depth.  
4. **@example/core** as the default.  

**Target Label:** `@example/core` (for unclassified cases).  

**Condition on Public Facts:**  
- **@example/quality**: `(a AND NOT b) AND (d OR e)`  
- **@example/payments**: `(a AND NOT b) AND NOT (d OR e)`  
- **@example/sdk-tooling**: `f AND c`  
- **@example/core**: Default.  

**Predicted Correctness:**  
- The revised rule resolves contradictions where test files under `payments` (e.g., `sdk/tests/payments/...`) were incorrectly labeled `@example/quality`.  
- It ensures only `sdk/src/payments/...` files with `v2`/`models` are assigned to `@example/quality`.  
- Files ending with `.py` and containing `generated` are explicitly assigned to `@example/sdk-tooling`, excluding cases like `sdk/src/orders/v1/custom/models/dispatch.py` (correctly labeled `@example/core`).  

**Uncertainty:**  
- The rule assumes `generated` files are strictly `@example/sdk-tooling`, but no counterexamples challenge this.  
- Test files under non-`payments` directories (e.g., `sdk/tests/orders/...`) are safely defaulted to `@example/core`.
