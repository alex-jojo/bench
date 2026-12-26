# L1 Skill Library

## CO01-001



**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the file belongs to the **@example/payments** team. Otherwise, if the path contains `generated` and `models` (regardless of depth), it belongs to **@example/sdk-tooling**. If the filename ends with `.py` and no other conditions apply, it belongs to **@example/core**. If none of these apply, default to **@example/quality**.

**Testable Condition:**  
For a given file path:  
1. If **a** is true (immediate `payments` directory after `sdk/src/` or `sdk/tests/`), assign **@example/payments**.  
2. Else if **c** (contains `generated`) AND **e** (contains `models`) are both true, assign **@example/sdk-tooling**.  
3. Else if **f** (filename ends with `.py`) is true, assign **@example/core**.  
4. Else, assign **@example/quality**.  

**Validation:**  
- The example submission for paths like `sdk/src/payments/...` incorrectly labeled **@example/core** (rule 1 overrides this).  
- The third path (`sdk/src/orders/v2/generated/models/...`) meets **c** and **e**, so it should be **@example/sdk-tooling**, not **@example/core**.  
- This rule rejects **@example/core** for non-.py files with `generated/models` and avoids mislabeling `payments` directories.

## CO01-002



**Revised Skill:**  
The correct label is determined by the following priority-based conditions:  

1. **@example/payments** is assigned if the path starts with `sdk/src/` or `sdk/tests/` and the **immediate next directory is `payments`** (fact **a**), **and** the path **does not contain `generated` or `models`** (facts **c** or **e**).  
2. **@example/quality** is assigned if the path starts with `sdk/tests/` (fact **b**) and contains **both `generated` or `models`** (facts **c** or **e**) **and** `v2` (fact **d**).  
3. **@example/sdk-tooling** is assigned if the path starts with `sdk/tests/` (fact **b**) and contains **`generated` or `models`** (facts **c** or **e**) **but not `v2`** (fact **d**), **and** the filename ends with `.py` (fact **f**).  
4. **@example/core** is the default for all other cases.  

**Key Uncertainties:**  
- The interaction between `v2` (fact **d**) and non-tests paths (e.g., `sdk/src/`) is unclear. For example, `sdk/src/payments/v2/generated/...` may not clearly map to a label.  
- The role of `.py` files (fact **f**) in `sdk/tests/` paths is inferred from counterexamples (e.g., `.test.ts` files may not qualify for `@example/sdk-tooling`).  
- The presence of `models` or `generated` in non-payments paths (e.g., `sdk/src/orders/...`) may override the `payments` condition (fact **a**) if not explicitly excluded.  

**Target Label:**  
- **@example/payments**: Payments directory in `sdk/src/` or `sdk/tests/` without `generated`/`models`.  
- **@example/quality**: Tests paths with `generated`/`models` + `v2`.  
- **@example/sdk-tooling**: Tests paths with `generated`/`models` but no `v2` and `.py` files.  
- **@example/core**: All other cases.  

**Predicted Correctness:**  
- Matches historical counterexamples where `v2` or `generated`/`models` in tests paths altered the label (e.g., `sdk/tests/payments/v2/...` → `@example/payments`, `sdk/tests/orders/v1/generated/...` → `@example/sdk-tooling` if `.py`).  
- May fail for unobserved cases involving:  
  - Non-tests paths with `generated`/`models` (e.g., `sdk/src/orders/v2/generated/...`).  
  - Tests paths with `generated`/`models` but non-`.py` filenames (e.g., `.test.ts`).

## CO01-003



**Revised Skill:**  
The correct label is determined by the following priority-based conditions:  

1. **@example/payments** if the path contains the directory `payments` immediately after `sdk/src/` or `sdk/tests/`, **regardless** of other directories (e.g., `generated`, `v2`, `models`).  
2. **@example/sdk-tooling** if the path includes **all three** directories `generated`, `v2`, and `models` at any depth.  
3. **@example/core** if the path starts with `sdk/tests/` and none of the above conditions apply.  
4. **@example/quality** is **not explicitly excluded** unless the path clearly involves non-test logic (e.g., `codecs`, `refunds`).  

**Target Label:**  
- For paths with `payments` immediately after `sdk/src/` or `sdk/tests/`, the label is **@example/payments**.  
- For paths with `generated`, `v2`, and `models` **all present**, the label is **@example/sdk-tooling**.  
- For paths starting with `sdk/tests/` and not meeting the above, the label is **@example/core**.  
- **@example/quality** is only assigned if the path explicitly involves quality checks (e.g., `test_`, `quality/`), which are **not observed** in the provided data.  

**Predicted Correctness:**  
- The revised conditions resolve contradictions in cross_feedback examples where `payments` takes precedence over `generated`/`v2`/`models`.  
- The exclusion of **@example/quality** remains uncertain, as its usage in the data (e.g., `test_dispatch.py`) lacks clear criteria.  

**Uncertainty:**  
- The interaction between `payments` and `generated`/`v2`/`models` is ambiguous without explicit prioritization rules.  
- **@example/quality** is inconsistently applied in the data, requiring further clarification on its triggers (e.g., test files, `quality/` directories).

## CO01-004



**Skill:**  
When a file path starts with `sdk/src/` or `sdk/tests/`, check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**). If true, assign to `@example/payments`. If not, check if the path starts with `sdk/tests/` (condition **b**), assigning to `@example/quality`. If neither, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, **e**), assigning to `@example/core`. If none apply, default to `@example/sdk-tooling`.  

**Testable Condition:**  
If a file path contains `generated`, `v2`, or `models` at any depth, and does not meet conditions **a** or **b**, it should be labeled `@example/core`, not `@example/sdk-tooling`. Rejection of `@example/sdk-tooling` in such cases confirms this rule.

## CO01-005



**Revised Skill:**  
The target label is determined by the following conditions:  
- **If the file path contains `generated`, `v2`, or `models` (at any depth), assign `@example/core`** **unless** the file is explicitly in `payments` (immediately after `sdk/src/` or `sdk/tests/`).  
- **If the file is in `payments` (immediately after `sdk/src/` or `sdk/tests/`) and does not contain `generated`, `v2`, or `models`, assign `@example/payments`.**  
- **If the file is in `tests` (starts with `sdk/tests/`) and does not contain `generated`, `v2`, or `models`, assign `@example/quality`.**  
- **If the file is not in `payments` or `tests` but contains `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.**  
- **Default to `@example/core` for all other cases.**  

**Predicted Correctness:**  
- **In-bucket records** align with the rule (e.g., `sdk/src/payments/v2/generated/...` is `@example/core` due to `generated`/`v2`).  
- **Cross-feedback counterexamples** show inconsistencies: files in `payments` or `tests` with `generated`, `v2`, or `models` were incorrectly labeled as `@example/payments`/`@example/quality` instead of `@example/core`. This suggests the rule’s prioritization of `generated`/`v2`/`models` over directory structure may conflict with actual labeling practices.  

**Uncertainty:**  
The rule’s accuracy depends on resolving contradictions where files in `payments`/`tests` with `generated`, `v2`, or `models` are labeled as `@example/core` (per the rule) but observed as `@example/payments`/`@example/quality` in counterexamples. This discrepancy remains unresolved in the current evidence.  

**Target Label:**  
`@example/core` (when `generated`, `v2`, or `models` are present **and** not in `payments`/`tests`) or context-specific labels (`@example/payments`, `@example/quality`, `@example/sdk-tooling`) otherwise.

## CO01-006



**Revised Skill:**  
The label `@example/payments` is assigned **only** if the file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`). This rule **overrides** any presence of `generated`, `v2`, or `models` directories in deeper paths. For all other paths (e.g., `sdk/src/models/`, `sdk/tests/orders/`, or `generated/models/`), the correct label is **uncertain** due to incomplete rules for non-`payments` cases.  

**Target Label:** `@example/payments`  
**Condition:**  
- **True** if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (e.g., `sdk/src/payments/v2/generated/...`, `sdk/tests/payments/models/...`).  
- **Uncertain** otherwise (e.g., `sdk/src/models/...`, `sdk/tests/orders/...`, `generated/v2/...`), as no explicit rules govern these cases.  

**Predicted Correctness:**  
- **True** for paths matching the `payments` condition (e.g., in `in_bucket` records).  
- **Uncertain** for other paths (e.g., `generated`, `v2`, `models` directories), as the evidence does not clarify how to resolve conflicts or defaults.  

**Key Observations:**  
- The `payments` condition is **unambiguously correct** for paths starting with `payments`.  
- Counterexamples (e.g., `sdk/src/payments/v2/generated/...`) confirm that the `payments` rule should override other directories.  
- Other directories (`generated`, `v2`, `models`) lack explicit rules, leaving their resolution **open**.  

**Uncertainties:**  
- Cases involving non-`payments` paths (e.g., `sdk/src/models/...`) remain unresolved due to missing rules.  
- The correct labels for such paths (e.g., `@example/core`, `@example/quality`) are not derivable from the current evidence.

## CO01-007



The reusable skill is: **If the file path starts with `sdk/tests/` (condition b) and contains the `v2` directory (condition d), assign the label `@example/quality`.**

This rule aligns with the observed example where all three paths begin with `sdk/tests/` and include `v2` in their directory structure, leading to the correct assignment of `@example/quality`. The presence of `v2` suggests version-specific testing, which the quality team likely oversees. Other conditions (e.g., `generated`, `models`) are not strictly required here, as the first path lacks them but still received the correct label. This rule prioritizes the combination of `b` and `d` as the decisive factors for the quality team's ownership.
