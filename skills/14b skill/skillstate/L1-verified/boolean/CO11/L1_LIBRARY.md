# L1 Skill Library

## CO11-001



**Revised Skill:**  
Assign ownership based on the following priority:  

1. **@example/core** if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` **and** contains `generated`, `v2`, or `models` (i.e., **a** or **b** with **c/d/e**).  
2. **@example/payments** if the path starts with `sdk/src/payments/` **and** does **not** contain `generated`, `v2`, or `models` (i.e., **a** without **c/d/e**).  
3. **@example/quality** if the path starts with `sdk/tests/` **and** is **not** under `payments` **and** does **not** contain `generated`, `v2`, or `models` (i.e., **b** without **a** or **c/d/e**).  
4. **@example/sdk-tooling** if the path contains `generated`, `v2`, or `models` **and** is **not** under `sdk/src/payments/` or `sdk/tests/payments/` (i.e., **c/d/e** without **a** or **b**).  
5. **@example/core** as the default for all other cases.  

**Target Label:**  
- **@example/core** for `sdk/src/payments/` or `sdk/tests/payments/` with `generated`, `v2`, or `models`.  
- **@example/payments** for `sdk/src/payments/` without `generated`, `v2`, or `models`.  
- **@example/quality** for `sdk/tests/...` not under `payments` and without `generated`, `v2`, or `models`.  
- **@example/sdk-tooling** for non-payments paths with `generated`, `v2`, or `models`.  
- **@example/core** otherwise.  

**Predicted Correctness:**  
- **@example/core** is assigned to test files under `payments` with tooling directories (confirmed by counterexamples).  
- **@example/payments** is assigned to `sdk/src/payments/...` without tooling directories.  
- **@example/quality** is assigned to `sdk/tests/...` not under `payments` and without tooling directories.  
- **@example/sdk-tooling** is assigned to non-payments paths with tooling directories.  

**Uncertainties:**  
- The distinction between `sdk/src/` and `sdk/tests/` under `payments` may not be fully clarified in all cases.  
- Some test files with tooling directories (e.g., `sdk/tests/orders/v2/generated/...`) are correctly labeled `@example/core`, which contradicts the original rule. This suggests the tooling directories in test files might not reliably indicate `@example/sdk-tooling`.  
- The fallback to `@example/core` may still apply to ambiguous cases, but its validity for non-payments test files remains uncertain.

## CO11-002



Skill: If a file path contains both `generated` and `v2` directory components, assign it to `@example/sdk-tooling`. This overrides other conditions because generated code in versioned directories typically belongs to tooling teams, not business modules or quality teams. The presence of `generated` and `v2` together strongly indicates auto-generated SDK artifacts, which are maintained by the SDK tooling team. 

Testable condition: If (c AND d) is true, the label should be `@example/sdk-tooling`. This rule would reject the submission of `@example/payments` in the example case, as the path contains both `generated` and `v2`.

## CO11-003



**Revised Skill:**  
If a path starts with `sdk/tests/` (condition **b**) and contains either `generated` (condition **c**) or `models` (condition **e**) at any depth, the correct label is `@example/sdk-tooling`. However, if the directory immediately after `sdk/tests/` is exactly `payments` (condition **a**), this rule is overridden, and the label becomes `@example/payments`. Otherwise, default to other rules.  

**Target Label:** `@example/sdk-tooling` (when **b** is true and (**c** or **e**) is true, and **a** is false).  

**Predicted Correctness:**  
- **True** for paths in `sdk/tests/` with `generated`/`models` and no `payments` directory.  
- **False** for paths in `sdk/tests/payments/` (condition **a** takes precedence).  

**Uncertainty:**  
- Some cross_feedback entries (e.g., `sdk/tests/payments/v2/generated/models/refund.test.ts` labeled as `@example/core`) contradict the rule, suggesting either mislabeled data or unaccounted conditions (e.g., `v2` or `custom` directories).  
- The presence of `custom` in paths like `sdk/tests/orders/v2/custom/models/test_dispatch.py` may imply a separate rule, but no evidence supports this.  

**Conclusion:**  
The rule holds for most cases where `b` and (`c` or `e`) are true and **a** is false. However, exceptions in the data (e.g., `@example/core` for `sdk/tests/payments/...`) remain unexplained and require further investigation.

## CO11-004



**Revised Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and contains `generated`, `v2`, or `models` at any depth, assign to `@example/core`. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` **and does not contain** `generated`, `v2`, or `models`, assign to `@example/payments`. If the path starts with `sdk/tests/` but not in `payments`, assign to `@example/quality`. If the path contains `generated`, `v2`, or `models` **and is not in payments**, assign to `@example/sdk-tooling`. If the filename ends with `.py` and none of the above apply, assign to `@example/core`. Otherwise, default to `@example/quality`.  

**Target Label:** `@example/core` (for `payments` paths with `generated`, `v2`, or `models`).  

**Condition on Public Facts:**  
- `payments` paths with `generated`, `v2`, or `models` → `@example/core`.  
- `payments` paths without `generated`, `v2`, or `models` → `@example/payments`.  
- `tests/` paths not in `payments` → `@example/quality`.  
- Non-`payments` paths with `generated`, `v2`, or `models` → `@example/sdk-tooling`.  
- `.py` files not covered by above → `@example/core`.  
- All else → `@example/quality`.  

**Predicted Correctness:**  
- `payments` paths with `generated`, `v2`, or `models` → `@example/core` (confirmed by counterexamples).  
- `payments` paths without those directories → `@example/payments`.  
- Non-`payments` paths with `generated`, `v2`, or `models` → `@example/sdk-tooling`.  
- `.py` files in non-tooling contexts → `@example/core`.  
- Unmatched cases → `@example/quality`.  

**Key Adjustments:**  
- Corrected the assumption that `generated`, `v2`, or `models` in `payments` paths belong to `@example/sdk-tooling`. Counterexamples confirm these paths are `@example/core`.  
- Separated `payments` and non-`payments` logic for `generated`, `v2`, or `models` to avoid conflating team ownership.  
- Clarified `.py` file handling to avoid ambiguity.  

**Uncertainty:**  
- Cases where `payments` paths with `generated`, `v2`, or `models` are correctly assigned to `@example/core` but might be misclassified as `@example/sdk-tooling` under prior rules.  
- Ambiguity remains for non-`payments` paths with `generated`, `v2`, or `models` if their team ownership is unclear.

## CO11-005



The reusable skill is:  
**If the path contains the directory component `generated` (c) or `models` (e), assign the label `@example/core`. Otherwise, if the path starts with `sdk/tests/` (b), assign `@example/quality`. If the path starts with `sdk/src/payments/` (a), assign `@example/payments`. Default to `@example/sdk-tooling` if none apply.**

**Testable condition**:  
A path that includes `generated` (c) or `models` (e) must be labeled `@example/core`. If the path starts with `sdk/tests/` (b) and lacks `generated`/`models`, label it `@example/quality`. If the path starts with `sdk/src/payments/` (a) and lacks `generated`/`models`, label it `@example/payments`. Unmatched paths default to `@example/sdk-tooling`.  

**Validation**:  
- For paths with `generated` or `models`, the label `@example/core` is correct.  
- Paths starting with `sdk/tests/` (b) without `generated`/`models` are labeled `@example/quality`.  
- Paths starting with `sdk/src/payments/` (a) without `generated`/`models` are labeled `@example/payments`.  
- All other cases default to `@example/sdk-tooling`.  

This rule aligns with the example's correct submission of `@example/core` for paths containing `generated` or `models`, and rejects other labels for those cases.

## CO11-006



**Reusable Skill:**  
If the file path starts with `sdk/tests/payments/` (satisfying condition **a**), assign the label `@example/payments`. This rule prioritizes condition **a** over other potential matches (e.g., `v2`, `models`, or `generated` directories) because **a** is evaluated first in the ordered conditions. The presence of `payments` immediately after `sdk/src/` or `sdk/tests/` unambiguously identifies the payments team, regardless of deeper directory structure or filename extensions.  

**Testable Condition:**  
When a file path starts with `sdk/tests/payments/` (condition **a** is true), the submitted label `@example/payments` is correct. If the path does not meet condition **a** but includes `generated` (c), `v2` (d), or `models` (e), further checks are required to determine the correct team.

## CO11-007



**Revised Skill:**  
Assign labels based on the following ordered conditions:  

1. **If the path starts with `sdk/tests/` and contains `v2` at any depth, assign `@example/quality`.**  
2. **If any directory component is `generated` or `models` at any depth, assign `@example/core`.**  
3. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.**  
4. **If the filename ends with `.py`, assign `@example/core`.**  
5. **Default to `@example/core`.**  

**Target Label:** `@example/payments` (when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, and does not contain `generated`/`models` or end with `.py`).  

**Predicted Correctness:**  
- **True** for paths like `sdk/tests/payments/v1/custom/refund.ts` (no `v2`, no `generated`/`models`, non-.py).  
- **False** for paths like `sdk/tests/payments/v2/generated/models/refund.test.ts` (overrides `payments` with `quality` due to `v2` in condition 1, but feedback shows correct label is `@example/core` due to `generated`/`models`).  

**Uncertainties:**  
- Condition 1 (tests/v2 → quality) conflicts with condition 2 (generated/models → core) when both apply. Feedback indicates `generated`/`models` should take precedence in such cases, but this is not explicitly resolved.  
- Paths in `sdk/src/` or `sdk/tests/` with non-`payments` modules (e.g., `orders`) default to `@example/core`, but feedback shows ambiguity in whether this is correct.  

**Counterexamples to Consider:**  
- `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts`: Correct label is `@example/quality` (per condition 1), but `generated`/`models` might override this.  
- `sdk/src/payments/v1/generated/models/refund.ts`: Correct label is `@example/core` (per condition 2), but feedback shows this is correct.  
- `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`: Default to `@example/core`, but feedback indicates this may not be correct.  

**Final Note:**  
The revised rule prioritizes `tests/v2` for `@example/quality`, followed by `generated`/`models` for `@example/core`, and explicitly checks for `payments` directories. However, conflicts arise when `v2` and `generated`/`models` coexist in tests, requiring further refinement.

## CO11-008



The reusable skill determines the team ownership based on the file path by evaluating three conditions in order:  
1. **If the path starts with `sdk/tests/` and contains `v2` and ends with `.py`**, assign `@example/sdk-tooling`.  
2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**, assign `@example/payments`.  
3. **If any directory component is `generated` or `models`**, assign `@example/quality`.  
Default to `@example/core` if none apply.  

This rule prioritizes test-specific tooling (`sdk-tooling`) for files in `sdk/tests/` with `v2` and `.py`, overrides with `payments` for direct `payments` directories, and falls back to `quality` for generated/model files. The default covers all other cases.
