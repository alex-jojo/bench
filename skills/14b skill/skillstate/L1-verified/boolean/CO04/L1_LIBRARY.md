# L1 Skill Library

## CO04-001



**Revised Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign **@example/payments**. If the path starts with `sdk/tests/` but **not** under `payments` (condition **b**), assign **@example/quality**. If any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, **e**), assign **@example/sdk-tooling**. Otherwise, default to **@example/core**.  

**Target Label:** `@example/payments`  
**Condition:** Path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**).  
**Predicted Correctness:** True for paths strictly under `payments` (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.ts`, `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts`). False for paths under `payments` with `generated`, `v2`, or `models` (e.g., `sdk/src/payments/v1/custom/models/refund.py`) due to **a** taking precedence over **c/d/e**.  

**Key Adjustments:**  
- Reversed the evaluation order to prioritize **a** (payments) over **c/d/e** (generated, v2, models) to resolve contradictions in feedback (e.g., `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` is **@example/payments**, not **@example/sdk-tooling**).  
- Maintains **@example/quality** for `sdk/tests/` paths **not** under `payments` (e.g., `sdk/tests/orders/v1/generated/models/test_dispatch.py`).  
- Assigns **@example/sdk-tooling** only when **a** and **b** are false, and **c/d/e** are true (e.g., `sdk/src/models/file.py`, `sdk/tests/other/v2/generated/models/file.test.ts`).  

**Uncertainties:**  
- Cases where `generated`, `v2`, or `models` appear **within** `payments` directories (e.g., `sdk/src/payments/v2/generated/models/refund.py`) are explicitly labeled **@example/payments**, even with **c/d/e** components, due to **a** overriding.  
- The original rule’s order (**c/d/e → a → b**) was incorrect and reversed to align with feedback.

## CO04-002



**Skill:**  
If the path contains **generated**, **v2**, and **models** directories, assign to **@example/sdk-tooling**. Otherwise, if the path starts with **sdk/src/payments** or **sdk/tests/payments**, assign to **@example/payments**. If the filename ends with **.py**, assign to **@example/core**. Default to **@example/quality**.  

**Testable Condition:**  
If a path includes **generated**, **v2**, and **models** directories (facts c, d, e), the correct label is **@example/sdk-tooling**. If the submitted label is **@example/payments** for such a path, it is incorrect.  

**Counterexample Check:**  
The observation `sdk/src/payments/v2/generated/models/refund.py` satisfies facts c, d, e (generated, v2, models). The correct label should be **@example/sdk-tooling**, not **@example/payments**, confirming the rule.

## CO04-003



**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, assign `@example/quality`. If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`. Default to `@example/core`.  

**Testable Condition:**  
For a file path, check:  
1. Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`? (a)  
2. If not, does the path start with `sdk/tests/`? (b)  
3. If not, does the path contain `generated`, `v2`, or `models` at any depth? (c, d, e)  
Assign the corresponding label based on the first true condition; default to `@example/core` if none apply.  

**Example Application:**  
- `sdk/tests/payments/...` → a is true → `@example/payments` (not `@example/quality`, as submitted in the example).  
- `sdk/src/.../generated/...` → c is true → `@example/sdk-tooling`.  
- `sdk/src/orders/...` with no `generated`, `v2`, or `models` → default → `@example/core`.

## CO04-004



**Revised Skill:**  
Assign `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**). Otherwise, if the path starts with `sdk/tests/` and includes both `generated` (c) and `models` (e) directories, assign to `@example/quality`. For `.py` files in `sdk/tests/` without `generated` or `models`, assign to `@example/core`. Default to `@example/sdk-tooling` for unclassified cases.  

**Target Label:** `@example/payments`  
**Condition on Public Facts:**  
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) override all other rules.  
- Paths in `sdk/tests/` with both `generated` (c) and `models` (e) directories are assigned to `@example/quality`.  
- `.py` files in `sdk/tests/` without `generated` or `models` go to `@example/core`.  

**Predicted Correctness:**  
- The revised rule resolves contradictions in cross_feedback by prioritizing **a** (immediate `payments` directory) over other conditions. For example, `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` is correctly labeled `@example/payments`, not `@example/quality` or `@example/core`.  
- Paths like `sdk/tests/orders/v1/generated/models/test_dispatch.py` (in_bucket) are now correctly excluded from `@example/sdk-tooling` and reassigned to `@example/quality` if they meet the generated/models criteria.  

**Uncertainties:**  
- The rule assumes `generated` and `models` in `sdk/tests/` paths imply `@example/quality`, but no explicit counterexamples contradict this.  
- The `.py` file rule for `@example/core` may require further validation if `generated` or `models` appear in nested directories.

## CO04-005



**Skill:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This rule overrides other conditions (like presence of `generated`, `v2`, or `models` directories, or `.py` files) because the immediate directory after `sdk/src/` or `sdk/tests/` being `payments` directly maps to the payments team.  

**Testable Condition:**  
When the path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the submitted label `@example/payments` is correct. If this condition is false, other rules (e.g., checking for `generated`, `v2`, or `models` directories) may apply, but they are not required for this case.  

**Rejection Logic:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, any label other than `@example/payments` is invalid. For example, a path like `sdk/tests/payments/v2/generated/file.py` still belongs to `@example/payments` because the `payments` directory is immediately after `sdk/tests/`.

## CO04-006



**Revised Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (a), the label is `@example/payments`. Otherwise, if the path starts with `sdk/tests/` (b), the label is `@example/quality`. This prioritizes `payments` for files under `sdk/tests/payments/...` and `quality` for other test files, resolving contradictions in the original rule.  

**Target Label:** `@example/quality` (for non-payments test files).  
**Condition on Public Facts:**  
1. If `a` is true (directory after `sdk/src/` or `sdk/tests/` is `payments`), label `@example/payments`.  
2. Else, if `b` is true (path starts with `sdk/tests/`), label `@example/quality`.  
3. Default to other conditions (e.g., `generated`, `v2`, `models`, or `@example/core`).  

**Predicted Correctness:**  
- For `in_bucket` records (e.g., `sdk/tests/orders/v2/generated/models/dispatch.test.ts`), the label `@example/quality` is correct.  
- For `cross_feedback` records where the path starts with `sdk/tests/payments/...`, the label should be `@example/payments` (correcting prior misassignments).  

**Uncertainty:**  
The revised rule resolves contradictions in the original skill but does not address cases where `generated`, `v2`, or `models` directories appear outside `sdk/tests/` or `sdk/src/payments/`. These would fall to the default logic, which remains unspecified.

## CO04-007



**Revised Skill:**  
If the file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate directory after `sdk/src/` or `sdk/tests/` is `payments`), the owning team is **@example/payments**. Otherwise, if the path contains `generated` or `models` at any depth **OR** starts with `sdk/tests/` and ends with `.py`, the owning team is **@example/sdk-tooling**. Otherwise, the default is **@example/core** or **@example/quality** based on unspecified rules.  

**Target Label:**  
- **@example/payments** when condition **a** is true.  
- **@example/sdk-tooling** when **(c OR e)** is true **OR** **(b AND f)** is true.  
- **@example/core/quality** otherwise (unobserved cases).  

**Predicted Correctness:**  
- **True** for in_bucket records (e.g., paths in `sdk/tests/orders/v1/generated/models/` or `sdk/src/orders/v2/generated/codecs/` are correctly labeled **@example/sdk-tooling**).  
- **False** for counterexamples where **a** overrides **c/e** (e.g., `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` → **@example/payments**, not **@example/sdk-tooling**).  

**Uncertainty:**  
- The default team (**@example/core** or **@example/quality**) is not explicitly defined by the given conditions.  
- No counterexamples exist for **@example/quality** or **@example/core**, so their assignment remains unobserved.
