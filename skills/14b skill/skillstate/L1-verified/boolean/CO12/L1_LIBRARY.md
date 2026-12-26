# L1 Skill Library

## CO12-001



**Revised Skill:**  
The target label is determined by the following ordered conditions:  
1. **If the path starts with `sdk/tests/` AND contains a directory named `generated` at any depth**, assign to `@example/core`.  
2. **If the path starts with `sdk/tests/`**, assign to `@example/quality`.  
3. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**, assign to `@example/payments`.  
4. **If the path contains a directory named `custom` OR `codecs` in `sdk/src/` at any depth**, assign to `@example/sdk-tooling`.  
5. **If the path contains a directory named `generated` at any depth**, assign to `@example/core`.  
6. **Default to `@example/core`**.  

**Key Adjustments:**  
- **Explicitly prioritize `custom`/`codecs` in `sdk/src/`** for `@example/sdk-tooling` (e.g., `sdk/src/orders/v1/custom/codecs/...`).  
- **Maintain `generated` in `sdk/tests/`** as `@example/core` to override `@example/quality`.  
- **Preserve `@example/payments`** for `payments` as the immediate directory after `sdk/src/` or `sdk/tests/`, regardless of deeper directories.  
- **Fallback to `@example/core`** for all other unclassified cases (e.g., `generated` in `src`, `models`, `v2`, or unclassified paths).  

**Predicted Correctness:**  
- Fixes mismatches where `generated` in `src` is incorrectly assigned to `@example/core` (e.g., `sdk/src/orders/v1/generated/...`).  
- Assigns `@example/sdk-tooling` to `custom`/`codecs` in `src` (e.g., `sdk/src/orders/v1/custom/codecs/...`).  
- Resolves conflicts between `generated` in `tests` and `@example/quality`.  
- Default `@example/core` covers unclassified paths (e.g., `models`, `v2`, or ambiguous cases).  

**Uncertainties:**  
- **No feedback confirms `@example/sdk-tooling`** for `custom`/`codecs` in `tests` (e.g., `sdk/tests/orders/v1/custom/codecs/...`).  
- **Ambiguity in `generated` in `src`** (e.g., `sdk/src/payments/v2/generated/...`) may require additional rules.  
- **No explicit rule for `models`** or `v2` directories, which may belong to `@example/core` or other teams.

## CO12-002



**Revised Skill:**  
The correct label is determined by evaluating the following ordered conditions:  

1. **If the path contains `generated` (fact c), assign to `@example/core`.**  
   - Example: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `@example/core` (contradicts earlier logic but aligns with feedback).  

2. **If the path contains `models` (fact e) AND ends with `.py` (fact f), assign to `@example/quality`.**  
   - Example: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → `@example/quality`.  

3. **If the path starts with `sdk/tests/` (fact b), assign to `@example/quality`.**  
   - Example: `sdk/tests/payments/v1/custom/models/refund.test.ts` → `@example/quality`.  

4. **If the path contains `v2` (fact d), assign to `@example/core`.**  
   - Example: `sdk/src/payments/v2/custom/codecs/refund_codec.ts` → `@example/core`.  

5. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (fact a), assign to `@example/payments`.**  
   - Example: `sdk/src/payments/v1/custom/codecs/refund_codec.py` → `@example/payments` (contradicted by feedback).  

6. **Default to `@example/sdk-tooling`** if none of the above apply.  

**Target Label:**  
`@example/core` is the observed winner in feedback for paths with `generated` or `v2`, but `@example/payments` is incorrectly applied in some cases (e.g., paths with `payments` but no `v2` or `models`).  

**Predicted Correctness:**  
- Paths with `generated` → `@example/core`.  
- Paths with `models` AND `.py` → `@example/quality`.  
- Paths starting with `sdk/tests/` → `@example/quality`.  
- Paths with `v2` → `@example/core`.  
- Paths with `payments` (but no `v2` or `models`) → `@example/payments` (contradicted by feedback).  

**Uncertainties:**  
- **Contradictions in feedback:**  
  - Paths with `payments` but no `v2` or `models` are labeled `@example/core` in feedback, violating the current logic.  
  - The role of `generated` (fact c) is now explicitly prioritized, but its interaction with `v2` or `payments` remains unclear.  
- **Unaddressed factors:**  
  - The presence of `custom` or `codecs` in paths (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`) may influence labeling but are not part of the defined facts.  

**Conclusion:**  
The revised rule incorporates `generated` as a priority condition for `@example/core`, aligns with feedback for `models`/`.py` and `sdk/tests/`, but still fails to reconcile contradictions where `payments` paths are labeled `@example/core` despite lacking `v2` or `models`. Further clarification is needed on the interplay between `payments`, `v2`, and unlisted directory components like `custom`.

## CO12-003



**Revised Skill:**  
The correct label is determined by the following priority-based conditions:  

1. **@example/payments** if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (e.g., `sdk/src/payments/`, `sdk/tests/payments/`). This rule **always overrides** all other conditions.  
2. **@example/sdk-tooling** if the path starts with `sdk/tests/` **and** contains a directory named `generated`, `v2`, or `models` (at any depth), **but only if** it does **not** fall under the `payments` rule.  
3. **@example/core** if the filename ends with `.py`.  
4. **@example/quality** as the default if none of the above apply.  

**Target Label:**  
The correct label for the `in_bucket` record is `@example/quality`, as the path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` starts with `sdk/tests/` and contains `generated`, but the filename ends with `.test.ts` (not `.py`), so it defaults to `@example/quality`.  

**Key Adjustments from Feedback:**  
- **Payments Rule Precedence:** Paths under `sdk/src/payments/` or `sdk/tests/payments/` are **always** assigned to `@example/payments`, even if they contain `generated`, `models`, or `v2`. This overrides earlier rules that incorrectly applied `@example/sdk-tooling` to such paths.  
- **Generated/Models in Tests:** Paths under `sdk/tests/` with `generated`, `v2`, or `models` (but **not** under `payments`) are assigned to `@example/sdk-tooling` **only if** they do not end with `.py`.  
- **.py Files:** Files ending with `.py` are **always** `@example/core`, regardless of other conditions.  

**Predicted Correctness:**  
- For paths under `sdk/src/payments/` or `sdk/tests/payments/`, the label is **always** `@example/payments`.  
- For paths starting with `sdk/tests/` and containing `generated`/`v2`/`models`, the label is **@example/sdk-tooling** **unless** the `payments` rule applies.  
- `.py` files are **always** `@example/core`.  
- All other cases default to `@example/quality`.  

**Uncertainty:**  
- **Inconsistencies in Data:** Some records (e.g., `sdk/tests/payments/v1/generated/models/refund.test.ts`) show `@example/core` as correct despite not ending with `.py`, suggesting either unaccounted exceptions or data errors.  
- **.py Files in Payments:** Files like `sdk/src/payments/v1/custom/codecs/refund_codec.py` should be `@example/core` (due to `.py`), but feedback indicates they were incorrectly labeled as `@example/quality`. This highlights a potential conflict between the `.py` rule and the `payments` rule.  

**Final Note:**  
The revised conditions align with the observed feedback, but edge cases (e.g., `.py` files under `payments`, or non-`.py` files labeled as `@example/core` without clear justification) remain unexplained and may require further clarification or additional rules.

## CO12-004



**Revised Skill:**  
The target label is **@example/core**. The condition is:  
- If the path contains `generated`, `models`, or `v2` (conditions **c**, **d**, or **e**), assign **@example/core**.  
- If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (**a**), assign **@example/payments**.  
- If the path starts with `sdk/tests/` but **a** is false, assign **@example/quality**.  
- Default to **@example/core** otherwise.  

**Predicted Correctness:**  
- Files with `generated`, `models`, or `v2` are assigned to **@example/core** regardless of other conditions (e.g., `sdk/src/payments/v2/...` or `sdk/tests/payments/v2/...`).  
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (where **a** is true) are assigned to **@example/payments** unless overridden by **c**, **d**, or **e**.  
- Paths in `sdk/tests/` but not in `payments` (e.g., `sdk/tests/orders/...`) are assigned to **@example/quality**.  
- All other cases default to **@example/core**.  

**Uncertainty:**  
- Some counterexamples (e.g., `sdk/tests/payments/v1/generated/models/refund.test.ts`) align with the revised rule (assigned to **@example/core** due to **c** and **e**).  
- However, cases like `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` (submitted as **@example/quality**, correct: false) suggest the revised rule may misclassify paths with **c**, **d**, or **e** in `sdk/tests/` directories, where **@example/quality** might still be valid. This ambiguity remains unresolved.

## CO12-005



**Inferred Skill:**  
If the file path includes the directory `generated`, the team is **@example/core**. This takes precedence over other conditions like `payments` directories or `v2/models` combinations. If `generated` is absent, check for `payments` in the immediate `sdk/src/` or `sdk/tests/` directory to assign **@example/payments**. If neither applies, look for `v2` and `models` together for **@example/sdk-tooling**, defaulting to **@example/quality** otherwise.  

**Testable Condition:**  
If a file path contains `generated` (fact c), the team is **@example/core** (correctness confirmed by the example). If `generated` is absent but `payments` appears immediately after `sdk/src/` or `sdk/tests/` (fact a), the team is **@example/payments**. If `v2` and `models` are both present (facts d and e), the team is **@example/sdk-tooling**. Otherwise, the default **@example/quality** applies.  

**Counterexample Check:**  
A file in `sdk/src/payments/v1/generated/models/file.py` would be labeled **@example/core** (due to `generated`), not **@example/payments**, overriding the `payments` directory rule. This aligns with the example’s outcome.

## CO12-006



**Revised Skill:**  
If any directory component in the path is exactly `models` (condition **e**), the label is `@example/core`. Otherwise, if the path starts with `sdk/tests/payments/` (condition **b**) and the directory immediately after `sdk/tests/` is `payments` (condition **a**), the label is `@example/payments`. If neither applies, the label defaults to another team (e.g., `@example/sdk-tooling` or `@example/quality`).  

**Target Label:** `@example/payments` (when **a** and **b** are true and **e** is false).  
**Condition:**  
1. **e** (any `models` directory in the path) → `@example/core`.  
2. **a AND b** (path starts with `sdk/tests/payments/` and `payments` is the immediate subdirectory under `sdk/tests/`) → `@example/payments`.  
3. Default to other labels if neither applies.  

**Predicted Correctness:**  
- Matches in_bucket records (e.g., paths without `models` and meeting **a** and **b**).  
- Resolves cross_feedback counterexamples (e.g., paths with `models` → `@example/core`).  
- Uncertainty remains for paths without `models` or `payments` (e.g., `sdk/src/core/` would default to `@example/core`, but this is not explicitly tested).  

**Key Insight:** The presence of `models` (condition **e**) overrides **a** and **b**, explaining why some `sdk/tests/payments/` paths are assigned to `@example/core`.

## CO12-007



**Revised Skill:**  
The target label is determined by the following priority-based conditions:  

1. **If the path is under `sdk/tests/payments` (both `a` and `b` are true):**  
   - Assign `@example/payments` regardless of other factors.  

2. **If the path starts with `sdk/tests/` (b is true) but is not under `payments` (a is false):**  
   - If the path includes `generated` (c), `models` (e), or `v2` (d):  
     - Assign `@example/core`.  
   - Otherwise:  
     - Assign `@example/quality`.  

3. **If the path is under `sdk/src/payments` (a is true):**  
   - If the file is in `generated` (c):  
     - Assign `@example/core`.  
   - Else:  
     - Assign `@example/quality` (regardless of `v2`, `models`, or file type).  

4. **For all other paths:**  
   - If the path includes `generated` (c), `models` (e), or `v2` (d):  
     - Assign `@example/core`.  
   - Else:  
     - Default to `@example/sdk-tooling`.  

**Predicted Correctness:**  
- **True** for cases where the path matches the above conditions (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py` → `@example/quality`, `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/payments`).  
- **False** for cases where the rule hierarchy incorrectly overrides conditions (e.g., `sdk/src/payments/v2/custom/models/refund.ts` → `@example/quality`, but earlier rules might have misapplied `d`/`e`).  

**Uncertainties:**  
- The role of file extensions (e.g., `.ts` vs `.py`) is unclear for non-`payments` paths.  
- The default `@example/sdk-tooling` may not be fully validated due to limited examples.

## CO12-008



**Skill:**  
If the file is a Python file (`f` is true), and it is not part of the `payments` module (`a` is false) and not in a `generated` directory (`c` is false), then label it as `@example/sdk-tooling`.  

**Testable Condition:**  
When `(f is true) AND (a is false) AND (c is false)`, the submitted label `@example/sdk-tooling` is correct.  

**Rationale:**  
The example paths all meet these criteria:  
- They are `.py` files (`f` true).  
- They are not in `payments` directories (`a` false).  
- They do not contain `generated` in any directory (`c` false).  
This pattern consistently maps to the `@example/sdk-tooling` team. Counterexamples (e.g., files in `payments`, `generated`, or non-`.py` files) would fall under other conditions or defaults.
