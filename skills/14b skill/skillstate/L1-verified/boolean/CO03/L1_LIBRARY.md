# L1 Skill Library

## CO03-001



**Revised Skill:**  
The target label is **@example/core**. The condition is:  
- If the path contains a directory component of `custom` or `quality` (at any depth), the label is **@example/quality**.  
- Else, if the path contains `generated`, `models`, or `v2` (at any depth), the label is **@example/sdk-tooling**.  
- Else, if the path starts with `sdk/src/payments` or `sdk/tests/payments`, the label is **@example/payments**.  
- Otherwise, the default is **@example/core**.  

**Predicted Correctness:**  
- **@example/quality** is correct only if `custom` or `quality` directories appear anywhere in the path.  
- **@example/sdk-tooling** is correct if `generated`, `models`, or `v2` appear in the path, **and** no `custom`/`quality` directories are present.  
- **@example/payments** is correct only if the path starts with `payments` and does **not** contain `generated`, `models`, `v2`, `custom`, or `quality` in any subdirectory.  
- **@example/core** applies to all other cases.  

**Unresolved Uncertainties:**  
- The interaction between `payments` and `generated`/`models`/`v2` in nested directories (e.g., `payments/v2/generated/...`) is ambiguous. Some examples show `@example/sdk-tooling` as correct, while others suggest `@example/core` or `@example/payments` might be valid.  
- No explicit rule exists for `custom` or `quality` directories in `sdk/src` or `sdk/tests` (e.g., `sdk/src/payments/custom/...`).  

**Counterexamples Highlighted:**  
- Paths with `custom` or `quality` were misclassified under `@example/sdk-tooling` or `@example/payments` (correct label: `@example/quality`).  
- Paths starting with `payments` but containing `generated`/`models`/`v2` were mislabeled `@example/payments` (correct label: `@example/sdk-tooling`).  
- Paths with `custom` in non-`payments` directories (e.g., `sdk/src/orders/v1/custom/...`) were mislabeled `@example/sdk-tooling` (correct label: `@example/quality`).  

**Conclusion:**  
The revised rule now explicitly prioritizes `custom`/`quality` directories over `generated`/`models`/`v2` and `payments` prefixes. However, edge cases involving nested `payments` subdirectories or non-`payments` paths with `custom`/`quality` require further clarification.

## CO03-002



**Revised Skill:**  
- **Target Label:** `@example/sdk-tooling`  
- **Condition:**  
  If the path starts with `sdk/tests/` **and** contains `generated`, `v2`, or `models` **and** ends with `.py`, assign to `@example/sdk-tooling`.  
  Else if the path starts with `sdk/tests/`, assign to `@example/quality`.  
  Else if the path starts with `sdk/src/` **and** contains `generated`, `v2`, or `models` **and** ends with `.py`, assign to `@example/sdk-tooling`.  
  Else if the directory immediately after `sdk/src/` is `payments`, assign to `@example/payments`.  
  Else, default to `@example/core`.  

**Predicted Correctness:**  
- The revised rule prioritizes `generated`, `v2`, or `models` with `.py` files in both `sdk/tests/` and `sdk/src/` paths, assigning them to `@example/sdk-tooling` to reflect tooling-related code.  
- For `sdk/src/` paths, the presence of `payments` as the immediate subdirectory overrides the `generated`, `v2`, or `models` rule **only if** the file is not explicitly tooling-related (e.g., not ending in `.py` or lacking the directories).  
- However, **uncertainty remains** in cases like `sdk/src/payments/v1/generated/models/refund.py`, where the correct label may depend on whether the file is part of the `payments` module or tooling infrastructure.  

**Key Uncertainties:**  
- Whether `@example/payments` should take precedence over `@example/sdk-tooling` in `sdk/src/payments/` paths with `generated`, `v2`, or `models` and `.py` files.  
- Whether `@example/core` is a valid fallback for `sdk/src/` paths without `generated`, `v2`, or `models`, or if such files should be assigned to `@example/payments` if under `sdk/src/payments/`.

## CO03-003



**Revised Skill:**  
The team label is determined by evaluating the path in this priority order:  
1. **If the path starts with `sdk/tests/`:**  
   - Assign `@example/core` if the path contains `models` (at any depth).  
   - Assign `@example/quality` if it does not contain `models`.  
2. **Else, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`:**  
   - Assign `@example/payments`.  
3. **Else, if the path contains `generated`, `v2`, or `models` (at any depth):**  
   - Assign `@example/sdk-tooling`.  
4. **Else:**  
   - Default to `@example/core`.  

**Target Label:** `@example/payments` (from cross_feedback records where paths under `sdk/src/payments/` were correctly labeled despite containing `generated` or `models`).  

**Condition on Public Facts:**  
- **Priority 1:** `sdk/tests/` paths with `models` → `@example/core`.  
- **Priority 2:** `sdk/tests/` paths without `models` → `@example/quality`.  
- **Priority 3:** Paths under `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`.  
- **Priority 4:** All other paths with `generated`, `v2`, or `models` → `@example/sdk-tooling`.  
- **Default:** `@example/core`.  

**Predicted Correctness:**  
- Resolves conflicts by prioritizing `payments` directories immediately after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.ts` → `@example/payments`).  
- Correctly labels `sdk/tests/` paths with/without `models` (e.g., `sdk/tests/payments/v1/models/test_refund.py` → `@example/core`).  
- Assigns `@example/sdk-tooling` to paths with `generated`, `v2`, or `models` outside `payments` (e.g., `sdk/src/orders/v1/custom/models/dispatch_codec.ts` → `@example/sdk-tooling`).  

**Uncertainty:**  
- **Unexplored:** The role of `.py` files (condition f) is not addressed in this dataset.  
- **Ambiguity:** Cases where `payments` appears deeper in the path (e.g., `sdk/src/orders/payments/...`) are not explicitly handled, as the rule only checks the immediate directory after `sdk/src/` or `sdk/tests/`.  

**Example Conflicts Resolved:**  
- `sdk/src/payments/v2/generated/codecs/refund_codec.ts` → `@example/payments` (correct).  
- `sdk/tests/payments/v1/models/test_refund.py` → `@example/core` (correct).  
- `sdk/src/orders/v1/custom/models/dispatch_codec.ts` → `@example/sdk-tooling` (correct).

## CO03-004



**Revised Condition**:  
Assign **@example/payments** if the path contains `sdk/src/payments/` **exclusively** (i.e., not nested under `generated`, `v2`, or `models`). Assign **@example/quality** if the path starts with `sdk/tests/` and does **not** contain `generated`, `v2`, or `models`. Assign **@example/sdk-tooling** if **any directory** is `generated`, `v2`, or `models` **and** the filename ends with `.py`, **provided** the path is **not** under `sdk/src/payments/` or `sdk/tests/`. Default to **@example/core** for all other cases.  

**Target Label**: @example/sdk-tooling  
**Condition**:  
1. **@example/payments** is assigned only if the path is **exclusively** under `sdk/src/payments/` (e.g., `sdk/src/payments/...`) and **not** nested in `generated`, `v2`, or `models`.  
2. **@example/quality** is assigned if the path starts with `sdk/tests/` **and** does **not** contain `generated`, `v2`, or `models` (e.g., `sdk/tests/...`).  
3. **@example/sdk-tooling** is assigned if **any directory** is `generated`, `v2`, or `models` **and** the filename ends with `.py`, **but only if** the path is **not** under `sdk/src/payments/` or `sdk/tests/` (e.g., `sdk/src/orders/v1/models/...`).  
4. **@example/core** is the fallback for all unclassified paths (e.g., `sdk/src/...` without `payments`, `tests`, or `generated/v2/models` + `.py`).  

**Predicted Correctness**:  
- **@example/payments** is correct for paths like `sdk/src/payments/...` that avoid `generated`, `v2`, or `models`.  
- **@example/quality** is correct for `sdk/tests/...` paths without `generated`, `v2`, or `models`.  
- **@example/sdk-tooling** is correct for paths with `generated`, `v2`, or `models` + `.py` **outside** `payments` or `tests`.  
- **@example/core** covers all other unclassified cases.  

**Uncertainty**:  
- **Paths under `sdk/src/payments/` with `generated`/`.py`** (e.g., `sdk/src/payments/v2/generated/...`) are ambiguous: the correct label may be **@example/payments** (per directory) or **@example/sdk-tooling** (per file type), but feedback indicates **@example/payments** is preferred.  
- **Paths under `sdk/tests/` with `generated`/`.py`** (e.g., `sdk/tests/payments/v1/generated/...`) are unclear: the feedback suggests **@example/core** may be correct, but the revised condition would assign **@example/quality** unless explicitly excluded.  
- **Paths under `sdk/src/` (non-payments) with `models`/`.py`** (e.g., `sdk/src/orders/v1/models/...`) may be misclassified as **@example/sdk-tooling** when the correct label is **@example/core**.  

**Key Adjustment**:  
The revised condition now **excludes** `generated`, `v2`, or `models` from overriding `payments` or `tests` by explicitly requiring those directories **not** to be present for `payments` or `quality`. This addresses conflicts where `generated`/`.py` files under `payments` or `tests` were incorrectly assigned to `sdk-tooling` or `quality`.

## CO03-005



**Skill:**  
If the file path starts with `sdk/tests/payments/` and contains both `generated` and `models` directories (at any depth), and the filename ends with `.py`, then the label is `@example/core`.  

**Rationale:**  
In the provided example, the path `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies:  
- Starts with `sdk/tests/payments/` (condition `a`),  
- Contains `generated` and `models` directories (facts `c` and `e`),  
- Ends with `.py` (fact `f`).  

Despite `a` suggesting a `@example/payments` label, the presence of `generated` and `models` in the path (facts `c` and `e`) combined with the test context (`b`) and `.py` extension (`f`) overrides the default, mapping to `@example/core`. This aligns with the observed correctness in the example.  

**Testable Condition:**  
If `a` is true AND `c` and `e` are true AND `f` is true, then the label is `@example/core`. Otherwise, evaluate other conditions or use the default.  

**Rejection Rule:**  
If the file path starts with `sdk/tests/payments/` and contains `generated` and `models` directories with a `.py` file, but the submitted label is not `@example/core`, reject it.

## CO03-006



**Skill:**  
If a file path starts with `sdk/src/` and contains the directory `generated` at any depth, and the filename ends with `.py`, then the team is `@example/payments`. This rule applies to paths like `sdk/src/payments/v1/generated/models/refund.py` and `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`, where the presence of `generated` and `.py` overrides the parent directory. If the path starts with `sdk/src/` and the immediate child directory is `payments`, it also maps to `@example/payments`.  

**Testable Condition:**  
If a path starts with `sdk/src/`, contains `generated` (at any depth), and ends with `.py`, then the label `@example/payments` is correct. If this condition is false, check if the immediate child of `sdk/src/` is `payments` (condition a). If neither applies, use the default team.  

**Counterexample Check:**  
A path like `sdk/src/core/generated/utils/config.py` would require further rules to determine the team, as it contains `generated` and `.py` but is not explicitly tied to `payments`. This highlights the need to refine conditions for edge cases.

## CO03-007



**Revised Skill:**  
The target label is **@example/quality**. The condition is:  
- **If** the path contains **'models' (e)**, **'tests' (b)**, or **'v2' (d)** **and** does **not** start with **'sdk/src/payments/'** or **'sdk/tests/payments/'** (i.e., **not a**), **then label @example/quality**.  
- **Otherwise**, if the path starts with **'sdk/src/payments/'** or **'sdk/tests/payments/'** (a), check for **'generated' (c)**:  
  - If **'generated'** is present, label **@example/payments**.  
  - If **'generated'** is not present, label **@example/quality** (if **b, d, or e** are present) or **@example/payments** (default).  
- **Else**, default to **@example/core**.  

**Predicted Correctness:**  
- **@example/quality** is correct for paths with **b, d, or e** **and** not in **a**.  
- **@example/payments** is correct for paths in **a** with **c** or without **b, d, e**.  
- **@example/core** is the fallback for paths not meeting any conditions.  

**Uncertainties:**  
- The exact role of **'generated' (c)** in non-'payments' paths (e.g., **@example/sdk-tooling** or **@example/core**) remains unclear.  
- Some **a** paths with **b, d, e** but no **c** may still require **@example/quality**, but this is not explicitly validated in counterexamples.

## CO03-008



The skill is to prioritize team ownership based on the presence of specific directory markers in the file path. If a file's path includes any of the directories `generated`, `v2`, or `models` at any depth, assign it to **@example/sdk-tooling**. If not, check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (indicating the `payments` module), assigning to **@example/payments**. If the path starts with `sdk/tests/` but not `payments`, assign to **@example/quality**. Otherwise, default to **@example/core**. This prioritizes generated/test infrastructure (`sdk-tooling`) over module-specific (`payments`) or test-only (`quality`) work, with a fallback for unrelated files.
