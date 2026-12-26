# L1 Skill Library

## CO02-001



**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign it to **@example/payments**.  
If the path starts with `sdk/tests/` (condition **b**) and contains any directory named `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign it to **@example/sdk-tooling**.  
If the filename ends with `.py` (condition **f**) and none of the above conditions apply, assign it to **@example/core**.  
Otherwise, assign it to **@example/quality** (default).  

**Testable Condition:**  
A file path that satisfies **a** (e.g., `sdk/src/payments/...`) must be labeled **@example/payments**, not **@example/core**. A submission of **@example/core** for such a path is incorrect.

## CO02-002



**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) and **does not** contain any directory components named `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), then the team is **@example/payments**. Otherwise, the team is not **@example/payments**.  

**Testable Condition:**  
- **If** (a is true) **AND** (c, d, and e are all false), then label **@example/payments** is correct.  
- **If** (a is true) **AND** (at least one of c, d, or e is true), then label **@example/payments** is incorrect.  

**Counterexample:**  
A path like `sdk/src/payments/custom/refund.ts` (no `generated`, `v2`, or `models`) would correctly map to **@example/payments**, while a path like `sdk/src/payments/v2/models/refund.ts` (contains `v2` and `models`) would not.  

**Unresolved Alternatives:**  
Other conditions (e.g., `@example/sdk-tooling` for generated files) require separate rules not covered here.

## CO02-003



**Revised Skill:**  
The target label is **`@example/payments`**. The condition is:  
- **If** the path starts with `sdk/src/payments/` or `sdk/tests/payments/` **at any depth**, assign to `@example/payments`.  
- **Else if** the path starts with `sdk/tests/` **and does not contain** `payments` at any depth, assign to `@example/quality`.  
- **Else if** the path contains `v2` or `models` at any depth **and starts with** `sdk/src/` or `sdk/tests/`, assign to `@example/core`.  
- **Else if** the path contains `generated` at any depth, assign to `@example/sdk-tooling`.  
- **Default** to `@example/sdk-tooling` otherwise.  

**Predicted Correctness:**  
This rule prioritizes the `payments` directory explicitly, ensuring paths under `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments` (even with `v2`/`models`). For `sdk/tests/` paths without `payments`, it assigns to `@example/quality`. The presence of `v2`/`models` in `sdk/src/` or `sdk/tests/` (excluding `payments`) directs to `@example/core`, while `generated` files go to `@example/sdk-tooling`.  

**Uncertainty:**  
- **Conflicts remain** for paths like `sdk/src/orders/v2/custom/models/dispatch.py`, where the correct label is `@example/payments` despite the absence of `payments` in the directory. This suggests an unaccounted exception or misalignment in the data.  
- **Ambiguity** persists for `sdk/tests/payments/` paths: the original rule assigns to `@example/payments`, but some counterexamples (e.g., `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`) were correctly labeled `@example/quality`, conflicting with the rule.  

**Key Observations:**  
- The presence of `payments` in the directory **overrides** `v2`/`models` for `@example/payments`.  
- `@example/quality` applies only to `sdk/tests/` paths **without** `payments` at any depth.  
- Cases involving `orders` or other directories with `v2`/`models` require clarification, as their correct labels (e.g., `@example/payments`) contradict the current logic.

## CO02-004



**Revised Condition:**  
Assign `@example/core` if:  
1. The path starts with `sdk/src/payments` or `sdk/tests/payments`.  
2. The path **does not** contain `generated` (anywhere).  
3. The filename ends with `.py`.  
4. The path includes `models` (anywhere).  

**Target Label:** `@example/core`  
**Predicted Correctness:**  
- Correctly assigns `@example/core` to files in `payments` directories with `.py` and `models`, excluding those with `generated`.  
- Resolves prior errors where `models`/`.py` were misapplied to non-`payments` paths.  
- Ensures `generated` in `payments` paths overrides `models`/`.py` checks (e.g., `sdk/src/payments/v1/generated/models/refund.ts` is not `@example/core`).  

**Uncertainty:**  
- Non-`payments` paths with `models`/`.py` (e.g., `sdk/src/orders/v2/custom/models/dispatch.py`) are not explicitly handled and may default to `@example/quality` or `@example/payments`, depending on other rules.  
- `v2`, `orders`, or other directories do not influence this rule but may require additional logic for edge cases (e.g., `generated` in non-`payments` paths).  

**Key Adjustment:**  
The `payments` directory check now takes precedence over generic patterns like `models` or `generated`, ensuring team ownership is determined first.

## CO02-005



**Revised Skill:**  
The target label is **@example/quality** if the path starts with `sdk/tests/` (condition b) or contains a `generated` directory (condition c). If the path contains a `models` directory (condition e), the label is **@example/core** unless the file is a `.py` (fact f) and the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) and no higher-priority condition applies, the label is **@example/payments**. Otherwise, the default is **@example/sdk-tooling**.  

**Key Adjustments:**  
- **Condition Order:** Prioritize `sdk/tests/` (condition b) and `generated` (c) first, then `models` (e), and finally `payments` (a). This resolves cases where `sdk/tests/` or `generated` override `payments`.  
- **Uncertainty:** `.py` files in `models` under `payments` retain the `payments` label (e.g., `sdk/src/payments/v2/models/refund.py` is labeled `@example/payments`).  
- **Unobserved Cases:** Paths with both `generated` and `models` under `payments` (e.g., `sdk/src/payments/v2/generated/models/...`) or non-`.py` files in `models` under `payments` (e.g., `sdk/src/payments/v2/models/dispatch.ts`).  

**Predicted Correctness:**  
- **@example/quality** if condition b or c is true.  
- **@example/core** if condition e is true and the file is not a `.py` in `payments`.  
- **@example/payments** if condition a is true and no higher-priority condition applies.  
- **@example/sdk-tooling** as a fallback.  

**Unobserved Cases:**  
- Conflict between `models` and `payments` for non-`.py` files.  
- Paths combining `generated` and `models` under `payments`.

## CO02-006



**Revised Skill:**  
The target label is `@example/quality`. The condition is: **If the path starts with `sdk/tests/` (condition b) AND (contains at least one of `generated`, `v2`, or `models` in its directory structure (conditions c, d, or e) OR the directory immediately after `sdk/tests/` is exactly `payments` (condition a)), then the team is `@example/quality`.**  

**Predicted Correctness:**  
- **True** for paths like `sdk/tests/payments/v1/custom/...` (satisfies condition a) or `sdk/tests/orders/v2/generated/...` (satisfies b + c/d/e).  
- **False** for test paths without `generated`, `v2`, `models`, or `payments` (e.g., `sdk/tests/core/utils/file.py` would default to other teams).  
- **Unresolved:** The role of `@example/sdk-tooling` and how `sdk/src/...` paths with `payments` are handled remains unspecified.  

**Key Observations:**  
- The contradiction in `sdk/tests/payments/v1/custom/...` is resolved by including condition a (payments in the immediate directory after `sdk/tests/`).  
- The rule now aligns with `in_bucket` records, including the previously conflicting case.  
- The `cross_feedback` example `sdk/tests/orders/v1/generated/models/...` confirms the rule holds for non-Python files (`.ts`).  

**Uncertainties:**  
- The presence of `payments` in the directory structure (condition a) may override other conditions, but this is not explicitly defined in the original rules.  
- The team `@example/sdk-tooling` is not addressed in the current rule, leaving its conditions unclear.  
- `sdk/src/...` paths with `payments` (condition a) may require a separate rule for `@example/payments`, but this is not covered here.  

**Conclusion:**  
The revised rule incorporates condition a (payments in `sdk/tests/...`) to resolve the contradiction, ensuring `@example/quality` is correctly assigned for test paths in the `payments` module even without `generated`, `v2`, or `models`. However, further clarification is needed for `@example/sdk-tooling` and `sdk/src/...` paths.
