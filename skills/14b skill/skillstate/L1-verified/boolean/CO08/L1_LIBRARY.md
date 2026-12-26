# L1 Skill Library

## CO08-001



**Revised Skill:**  
The target label is determined by the following conditions in order:  
1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.**  
2. **If the path starts with `sdk/tests/` and contains the directory `models` (at any depth), assign to `@example/sdk-tooling`.**  
3. **If the filename ends with `.py` and the path does not match the above conditions, assign to `@example/core`.**  
4. **Default to `@example/quality`.**  

**Key Adjustments:**  
- Prioritizes `@example/payments` for paths explicitly under `payments/` in `sdk/src` or `sdk/tests`.  
- Assigns `@example/sdk-tooling` to any `sdk/tests/` path containing `models`, regardless of other directories (e.g., `v2`, `generated`).  
- Assigns `@example/core` only to `.py` files not covered by earlier rules.  
- Default to `@example/quality` for all other cases.  

**Example Contradictions Addressed:**  
- `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` → now correctly assigned to `@example/payments` (due to `payments/` prefix).  
- `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → now correctly assigned to `@example/sdk-tooling` (due to `models` in `sdk/tests/`).  
- `sdk/src/orders/v2/custom/models/dispatch.py` → now defaults to `@example/quality` (not `@example/core` due to lack of `payments/` and `models` in `sdk/src`).  

**Predicted Correctness:**  
- **`@example/payments`**: Correct for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.  
- **`@example/sdk-tooling`**: Correct for `sdk/tests/` paths with `models`.  
- **`@example/core`**: Correct for `.py` files not in `payments/` or `models/`.  
- **`@example/quality`**: Default for unclassified cases.  

**Uncertainties:**  
- The revised rule may overassign `@example/sdk-tooling` to `sdk/tests/` paths with `models` but unrelated to generated/test utilities. This requires further validation against edge cases not in the provided data.

## CO08-002



**Revised Skill:**  
The target label is **@example/core**. The condition is: **If the file path contains any directory component `generated`, `v2`, or `models` AND the filename ends with `.py`, assign to @example/sdk-tooling. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (ignoring deeper directories), assign to @example/payments. Otherwise, default to @example/core.**  

**Predicted Correctness:**  
- **@example/sdk-tooling** is correct when the path includes `generated`, `v2`, or `models` and ends with `.py`, **unless** the path is explicitly in `payments` (immediately after `sdk/src/` or `sdk/tests/`).  
- **@example/payments** is correct if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (ignoring deeper directories like `v2` or `models`).  
- **@example/core** is the fallback for all other cases, including paths in `payments` that also contain `generated`, `v2`, or `models` with `.py` (e.g., `sdk/src/payments/v2/generated/...`).  

**Uncertainties:**  
- Contradictions arise when paths are in `payments` and also contain `generated`, `v2`, or `models` with `.py` (e.g., `sdk/src/payments/v2/generated/...`). These cases are inconsistently labeled as **@example/core** or **@example/payments**, suggesting the `payments` condition may not override the `generated/v2/models` rule as intended.  
- The presence of `payments` in deeper directories (not immediately after `sdk/src/` or `sdk/tests/`) may not trigger the **@example/payments** label, but this is untested in the data.  

**Conclusion:**  
The rule prioritizes `generated`, `v2`, or `models` with `.py` for **@example/sdk-tooling**, but **@example/payments** takes precedence for paths explicitly starting with `sdk/src/payments/` or `sdk/tests/payments/`. However, cases involving `payments` and `generated/v2/models` remain ambiguous, requiring further clarification to resolve conflicts.

## CO08-003



**Revised Skill:**  
Team ownership is determined by evaluating the file path against these prioritized conditions:  

1. **@example/payments**: Assign if the path **starts with** `sdk/src/payments` or `sdk/tests/payments`. This ensures all files in the payments module are owned by the payments team, regardless of file extension.  
2. **@example/quality**: Assign if the path contains `generated`, `v2`, or `models` **at any depth** **and does not start with** `sdk/src/payments` or `sdk/tests/payments`. This captures generated/test infrastructure unrelated to payments.  
3. **@example/sdk-tooling**: Assign if the path contains **both** `v2` and `models` **at any depth** **and does not start with** `sdk/src/payments` or `sdk/tests/payments`. This targets versioned model structures explicitly.  
4. **@example/core**: Default for all other cases.  

**Target Label:**  
- **@example/payments** is prioritized for files in `payments` directories.  
- **@example/quality** and **@example/sdk-tooling** are secondary, avoiding conflicts with explicit payments ownership.  
- **@example/core** is the fallback for unclassified paths.  

**Predicted Correctness:**  
- **Payments**: Correctly captures all files in `payments` directories, even if they are tests or non-Python files (e.g., `.ts`, `.test.ts`).  
- **Quality**: Covers generated/test infrastructure (e.g., `v2/models`, `generated`) outside payments.  
- **SDK Tooling**: Targets paths with both `v2` and `models` (e.g., `v2/models/codecs`) outside payments.  
- **Core**: Applies only when no other conditions match (e.g., `sdk/src/orders/dispatch.ts`).  

**Uncertainties:**  
- Overlapping conditions (e.g., `payments/models` with `v2`) may require further validation.  
- Some test files in `payments` (e.g., `.test.ts`) may be misclassified if the model assumes `.py` is required, but counterexamples show `.test.ts` files are correctly assigned to payments.  

**Key Counterexamples Addressed:**  
- `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` is correctly assigned to `@example/payments` (no `.py` required).  
- `sdk/src/payments/v1/custom/models/refund.py` is correctly assigned to `@example/payments` (path starts with `payments`).  
- `sdk/src/orders/v2/custom/models/dispatch.ts` is correctly assigned to `@example/core` (not `sdk-tooling`) if it lacks both `v2` and `models` (but this example contradicts, suggesting a need to refine `sdk-tooling` conditions).  

**Conclusion:**  
The revised rule prioritizes explicit ownership markers in the path (e.g., `payments`) and avoids structural patterns that might conflict with direct module ownership. The `.py` requirement for payments was removed to align with counterexamples showing non-Python files in `payments` are correctly owned by the payments team.

## CO08-004



**Inferred Skill:**  
If a file path contains `generated` and `models` directories and ends with `.py`, assign to **@example/core**.  

**Testable Condition:**  
When **c (generated)** AND **e (models)** AND **f (.py)** are all true, the correct label is **@example/core**.  

**Rationale:**  
The example path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **c**, **e**, and **f**. Despite starting with `sdk/tests/` (condition **b**), the presence of `generated` and `models` directories, combined with the `.py` extension, overrides the default team assignment and maps to **@example/core**. This rule aligns with the observed outcome and avoids conflicts with other conditions like **a** (which would map to payments but was not selected here).  

**Rejection Note:**  
If a file meets **c**, **e**, and **f**, but is labeled differently (e.g., **@example/payments**), that label would be incorrect.

## CO08-005



**Revised Skill:**  
The target label is `@example/payments`. The condition is: **If the path contains the directory `payments` at any depth, or starts with `sdk/tests/` and includes `generated`, `models`, or `v2`, then the file is owned by `@example/payments`.** If neither applies, check if the path starts with `sdk/tests/` (condition **b**) and includes `generated`, `models`, or `v2` (conditions **c**, **e**, **d**) to assign `@example/quality` or `@example/sdk-tooling`. If none apply, default to `@example/core`.  

**Predicted Correctness:**  
- Paths with `payments` anywhere (e.g., `sdk/src/payments/...`, `sdk/tests/orders/v1/payments/...`) → `@example/payments`.  
- Paths starting with `sdk/tests/` and containing `generated`, `models`, or `v2` (e.g., `sdk/tests/orders/v1/generated/...`) → `@example/payments`.  
- Paths starting with `sdk/tests/` but not containing `generated`, `models`, or `v2` → `@example/quality` or `@example/sdk-tooling` (depending on other factors).  
- All other paths → `@example/core`.  

**Uncertainties:**  
- The in_bucket records show that `@example/payments` is assigned to paths without `payments` (e.g., `sdk/tests/orders/v1/generated/...`), suggesting that `generated`, `models`, or `v2` in `sdk/tests/` paths may independently trigger this label. However, this contradicts the original rule that `payments` must be explicitly present.  
- The third in_bucket record (`sdk/src/orders/v2/custom/models/dispatch.py`) is labeled `@example/payments` despite no `payments` or `generated`/`models`/`v2` in the `sdk/tests/` directory, implying an unobserved condition (e.g., `v2` or `models` in `sdk/src/` might also trigger `@example/payments`).  
- Cross_feedback records indicate that paths with `generated`, `models`, or `v2` in `sdk/tests/` may sometimes be mislabeled as `@example/core` or `@example/quality`, but this is unconfirmed due to limited counterexamples.  

**Conclusion:**  
The revised condition aligns with in_bucket data but introduces ambiguity by allowing `@example/payments` for `sdk/tests/` paths with `generated`, `models`, or `v2`, even without `payments`. This may overgeneralize, but the data implies it is necessary to match observed correctness.

## CO08-006



**Revised Skill:**  
The target label is **@example/quality**. The condition is:  
- **@example/quality** applies if the path contains `models` or `generated` **and** is in `sdk/src/payments/` (regardless of file type).  
- **@example/payments** applies if the path starts with `sdk/src/payments/` and the file is `.py`, or if it starts with `sdk/tests/payments/` (any file).  
- **@example/core** applies if the path contains `models` or `generated` but is **not** in `payments`, or if none of the above conditions are met.  

**Predicted Correctness:**  
- **@example/quality** is assigned to `models`/`generated` files in `sdk/src/payments/`.  
- **@example/payments** is assigned to `.py` files in `sdk/src/payments/` or any file in `sdk/tests/payments/`.  
- **@example/core** is the fallback for all other cases, including `models`/`generated` in non-payments directories.  

**Uncertainty:**  
- **Ambiguity in `sdk/tests/payments/`**: The rule labels `sdk/tests/payments/` as `@example/payments`, but counterexamples (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py`) suggest `models`/`generated` in `tests/payments` might belong to `@example/quality` or `@example/core`.  
- **Conflict in `sdk/src/payments/`**: Files with `models`/`generated` (e.g., `sdk/src/payments/v1/custom/models/refund.py`) are labeled `@example/quality`, but `.py` files in `sdk/src/payments/` are labeled `@example/payments`, creating a potential overlap.  

**Key Adjustments from Original Rule:**  
- Prioritizes `models`/`generated` in `sdk/src/payments/` for `@example/quality`.  
- Explicitly separates `sdk/src/payments/` (`.py` files → `@example/payments`) from `sdk/tests/payments/` (any file → `@example/payments`).  
- Assigns `models`/`generated` in non-payments to `@example/core`, resolving contradictions in cross-feedback.

## CO08-007



**Revised Skill:**  
The team ownership is determined by the following priority conditions:  

1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`** (condition **a**), the file is owned by `@example/payments`.  
2. **If the path starts with `sdk/tests/`** (condition **b**), the file is owned by `@example/core`.  
3. **If any directory component is `generated` or `models`** (conditions **c** or **e**), the file is owned by `@example/sdk-tooling`.  
4. **Otherwise**, the default team is `@example/core`.  

**Target Label:**  
- `@example/core` (applies to most cases not covered by higher-priority conditions).  

**Predicted Correctness:**  
- **True** for paths matching conditions **a**, **b**, or **c/e** (e.g., `sdk/src/payments/v2/generated/models/refund_codec.py` → `@example/payments`, `sdk/tests/orders/v2/models/test_dispatch.py` → `@example/core`).  
- **False** for cases where higher-priority conditions are overridden (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py` → `@example/payments`, not `@example/core`).  

**Uncertainty:**  
- The rule does not resolve cases where `@example/quality` is the correct label (e.g., `sdk/src/payments/v1/generated/codecs/refund_codec.ts` → `@example/quality`). These cases likely depend on unaccounted factors like file type (`.ts`), versioning (`v1`/`v2`), or other directory components, which remain unobserved in the provided data.
