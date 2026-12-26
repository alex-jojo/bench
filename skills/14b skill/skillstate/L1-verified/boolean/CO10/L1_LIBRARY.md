# L1 Skill Library

## CO10-001



**Revised Skill:**  
The target label is **@example/sdk-tooling** for paths containing `generated`, `v2`, or `models` (conditions c, d, e). If none of these are present, check if the path starts with `sdk/src/payments` or `sdk/tests/payments` (condition a), assigning to **@example/payments**. Otherwise, default to **@example/core** or **@example/quality** based on unmentioned rules.  

**Testable Condition:**  
- If **c OR d OR e** is true → label is **@example/sdk-tooling**.  
- Else, if **a** is true → label is **@example/payments**.  
- Else, use default (**@example/core** or **@example/quality**).  

**Predicted Correctness:**  
- For `sdk/src/payments/v2/generated/models/refund.py`: Contains `generated`, `v2`, and `models` → **@example/sdk-tooling** (correct).  
- For `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`: Contains `v2` and `generated` → **@example/sdk-tooling** (correct).  

**Uncertainty:**  
The default behavior (core/quality) remains ambiguous due to insufficient examples. Some counterexamples (e.g., `sdk/src/payments/v2/custom/models/refund.py` being labeled **@example/core**) suggest that the presence of `v2`/`models` may not always override `payments`, but the revised rule prioritizes `generated`, `v2`, or `models` as the primary condition.

## CO10-002



The skill determines team ownership based on directory structure:  
**If a file is in a `generated` or `models` directory**, assign to `@example/sdk-tooling`.  
**Otherwise, if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`**, assign to `@example/payments`.  
**Otherwise**, default to other teams.  

This prioritizes `generated`/`models` directories over `payments` paths, explaining why the submission `@example/payments` was incorrect when `models` was present.

## CO10-003



**Revised Skill:**  
Assign **@example/sdk-tooling** if the path contains `generated`, `models`, or `v2` at any depth **and** ends with `.py`. Otherwise, if the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign **@example/payments**. If the path starts with `sdk/tests/` but does not meet the `payments` condition, assign **@example/quality**. Default to **@example/core** otherwise.  

**Target Label:**  
- **@example/sdk-tooling** (if `generated`, `models`, or `v2` + `.py`)  
- **@example/payments** (if path starts with `sdk/src/payments` or `sdk/tests/payments`)  
- **@example/quality** (if path starts with `sdk/tests/` but not `payments`)  
- **@example/core** (otherwise)  

**Predicted Correctness:**  
- **@example/sdk-tooling** is prioritized over `payments` conditions (e.g., `sdk/src/payments/v2/generated/models/refund.py` → **@example/sdk-tooling**).  
- **@example/payments** applies strictly to paths starting with `sdk/src/payments` or `sdk/tests/payments`.  
- **@example/quality** applies only to `sdk/tests/` paths **not** under `payments`.  
- **@example/core** is the fallback for all other cases.  

**Uncertainty:**  
- Contradictory cases (e.g., `sdk/src/orders/v1/generated/models/dispatch.py` being labeled **@example/core** despite meeting `generated` + `.py`) suggest ambiguity in the rule's hierarchy or exceptions not fully captured by the conditions.  
- The presence of `payments` in non-`sdk/src`/`sdk/tests` paths (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → **@example/payments**) remains unexplained by the current logic.

## CO10-004



**Skill:**  
If the path starts with `sdk/tests/` and the next directory is exactly `payments` (condition a), label as `@example/payments`. If the path contains `generated` or `models` (conditions c or e) and ends with `.py` (condition f), label as `@example/core`. Otherwise, if the path starts with `sdk/tests/` (condition b), label as `@example/quality`. Default to `@example/sdk-tooling`.  

**Testable Condition:**  
For a given path:  
- If `a` is true (directory after `sdk/src/` or `sdk/tests/` is `payments`), assign `@example/payments`.  
- Else if `(c OR e) AND f` (contains `generated`/`models` and ends with `.py`), assign `@example/core`.  
- Else if `b` is true (starts with `sdk/tests/`), assign `@example/quality`.  
- Else, default to `@example/sdk-tooling`.  

**Validation Against Example:**  
- `sdk/tests/payments/v2/custom/models/test_refund.py` → `a` is true → `@example/payments` (correct).  
- `sdk/src/orders/v1/generated/models/dispatch.py` → `(c AND e AND f)` → `@example/core` (correct, not `@example/sdk-tooling`).  
- `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` → `b` is true but no `a`/`c`/`e` → `@example/quality` (correct).  

**Rejection Rule:**  
If a submission labels a path with `@example/sdk-tooling` when `(c OR e) AND f` is true, it is incorrect.

## CO10-005



**Revised Skill:**  
The owning team is determined by evaluating path components in this priority:  
1. **If the path starts with `sdk/tests/`**, assign to `@example/quality`.  
2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**, assign to `@example/payments`.  
3. **If the path contains both `generated` and `models` directories at any depth**, assign to `@example/core`.  
4. **Otherwise, default to `@example/sdk-tooling`**.  

**Target Label:** `@example/core`  
**Condition on Public Facts:**  
- The path must contain both `generated` and `models` directories at any depth.  
- This condition is evaluated **after** checking for `sdk/tests/` and `payments` paths.  

**Predicted Correctness:**  
- The in_bucket example (`@example/core`) is correctly labeled due to the presence of `generated` and `models`.  
- Counterexamples where `sdk/tests/` paths were misassigned to `@example/payments` are resolved by prioritizing the `sdk/tests/` check over the `payments` check.  
- Uncertainty remains for cases like `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` (correct label `@example/core` but no `generated`/`models` directories), suggesting either missing criteria or inconsistent feedback.  

**Key Adjustments:**  
- **Priority Order:** `sdk/tests/` checks (condition 1) now override `payments` checks (condition 2) to align with feedback.  
- **Generated/Models Check:** Only triggers if `sdk/tests/` and `payments` conditions are explicitly unmet.  
- **Default:** `@example/sdk-tooling` applies to all remaining cases.  

**Remaining Uncertainty:**  
- Cases where `@example/core` is the correct label but the path lacks `generated` and `models` directories (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`). This suggests the current conditions may not fully capture the team ownership logic for `@example/core`.

## CO10-006



**Revised Skill Inference:**  
The label is determined by the following priority conditions:  

1. **@example/quality**: If the path starts with `sdk/tests/` **and is not under `payments`** (e.g., `sdk/tests/orders/...`).  
2. **@example/sdk-tooling**:  
   - If the path is under `sdk/tests/payments` (test files for payments).  
   - If the file is in a `generated` or `models` directory **and is under `payments`** (e.g., `sdk/src/payments/generated/...`).  
3. **@example/payments**:  
   - If the filename ends with `.py` **and is not in `generated`/`models`** (regardless of module).  
   - If the path is under `sdk/src/payments` **and not in `generated`/`models`**.  
4. **@example/core**: Default for all other cases (e.g., non-`.py` files, `generated`/`models` files outside `payments`, or files not matching specific rules).  

**Target Label:** `@example/payments`  
**Predicted Correctness:**  
- Correctly labels **@example/quality** for test files outside `payments`.  
- Correctly labels **@example/sdk-tooling** for test files under `payments` and generated/models files under `payments`.  
- Correctly labels **@example/payments** for `.py` files not in `generated`/`models` (even if outside `payments`) and source files under `payments`.  
- **@example/core** is the fallback for files not matching any specific rule (e.g., `generated`/`models` files outside `payments`, non-`.py` files).  

**Uncertainty:**  
- The fallback for non-`.py` files not in `generated`/`models` (e.g., `sdk/src/orders/...`) is untested but implied by the in_bucket example.  
- No evidence supports `@example/core` as the correct label for `generated`/`models` files outside `payments`; this remains unverified.  
- Cross_feedback indicates inconsistencies in test file labeling under `payments`, suggesting potential ambiguity in distinguishing between `@example/sdk-tooling` and `@example/quality` for such cases.

## CO10-007



Skill:  
If the path starts with `sdk/tests/` and the immediate directory after is `payments`, assign to `@example/quality`. If the path contains `generated` or `models` at any depth, assign to `@example/sdk-tooling`. If the filename ends with `.py`, assign to `@example/core`. Otherwise, default to `@example/payments`.  

**Testable Condition**:  
When a path starts with `sdk/tests/` and the immediate directory after is `payments`, the correct label is `@example/quality` (confirmed by the example submission). If the path includes `generated`, `models`, or ends with `.py`, the label maps to `@example/sdk-tooling` or `@example/core` respectively. All other cases default to `@example/payments`.  

**Counterexamples**:  
- A path like `sdk/src/payments/models/file.py` would trigger `models` and `.py`, requiring prioritization of the `models` condition over the default.  
- A path like `sdk/tests/orders/v1/custom/models/dispatch.test.ts` (from the example) would not match `payments`, so it would default to `@example/payments` unless another condition applies.

## CO10-008



**Skill:**  
If a file's path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) **and** the filename ends with `.py` (condition **f**), the team is **@example/sdk-tooling**. This overrides the module's expected ownership (e.g., `payments`) and applies to all Python files in the `payments` directory, regardless of subdirectories like `v2`, `generated`, or `models`.  

**Testable Condition:**  
If **a** is true **and** **f** is true, label as **@example/sdk-tooling**. Otherwise, evaluate other conditions.  

**Counterexamples:**  
- A `.py` file in `sdk/src/payments/` (e.g., `sdk/src/payments/utils.py`) would be labeled **@example/sdk-tooling**.  
- A non-`.py` file in `sdk/src/payments/` (e.g., `sdk/src/payments/README.md`) would not match this rule and fall to other conditions.  
- A `.py` file in `sdk/src/core/` (not under `payments`) would not trigger this rule.  

This rule aligns with the example's correctness, where all inputs satisfied **a** and **f**, resulting in the **@example/sdk-tooling** label.
