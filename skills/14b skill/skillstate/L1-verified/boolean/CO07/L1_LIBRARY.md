# L1 Skill Library

## CO07-001



**Skill:**  
If the file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign it to **@example/payments**. This is determined by checking whether the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, regardless of deeper nested directories or the filename.  

**Testable Condition:**  
When a file path begins with `sdk/src/payments/` or `sdk/tests/payments/`, the correct label is **@example/payments**. This rule overrides other conditions (e.g., `generated`, `v2`, `models`, or `.py` extensions) because the presence of `payments` in the immediate subdirectory of `sdk/src` or `sdk/tests` unambiguously identifies ownership.  

**Counterexample Check:**  
A path like `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies this rule (starts with `sdk/tests/payments/`), so it should be labeled **@example/payments**, not **@example/core** (as in the provided incorrect submission).  

**Unresolved Alternatives:**  
Paths not starting with `sdk/src/payments/` or `sdk/tests/payments/` require evaluating other conditions (e.g., `generated`, `v2`, or `models` directories) or defaulting to **@example/core** or **@example/quality** based on additional rules not observed in this example.

## CO07-002



**Revised Skill:**  
If the path is under `payments` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), assign to **@example/core**. If the path starts with `sdk/tests/` and contains `generated` or `v2` directories, assign to **@example/quality**. If the filename ends with `.py`, assign to **@example/sdk-tooling**. Otherwise, default to **@example/payments**.  

**Target Label:** `@example/core`  
**Condition on Public Facts:**  
1. **If** `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`), **label is** `@example/core`.  
2. **Else if** `b` (starts with `sdk/tests/`) **AND** (`c` OR `d`), **label is** `@example/quality`.  
3. **Else if** `f` (filename ends with `.py`), **label is** `@example/sdk-tooling`.  
4. **Else**, default to `@example/payments`.  

**Predicted Correctness:**  
- For paths under `payments` (regardless of `models`, `generated`, or `v2`), the label is **always** `@example/core`.  
- For paths starting with `sdk/tests/` and containing `generated` or `v2`, the label is `@example/quality`.  
- For `.py` files not under `payments` or `sdk/tests/`, the label is `@example/sdk-tooling`.  
- All other cases default to `@example/payments`.  

**Key Adjustments:**  
- The original rule requiring `models` for `@example/core` was replaced with a strict check for `a` (paths under `payments`).  
- This explains feedback cases where paths under `payments` (even without `models`) were correctly labeled `@example/core`.  
- Paths under `sdk/tests/` with `generated`/`v2` now correctly override to `@example/quality` only when not under `payments`.  

**Uncertainties:**  
- The revised rule assumes all `payments`-related paths belong to `@example/core`, which may conflict with future edge cases (e.g., `payments`-related files in `sdk/src/` that are not business logic).  
- No counterexamples exist for `@example/core` under `payments` (all feedback supports this rule), but unobserved cases remain.

## CO07-003



**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), the file belongs to the `@example/payments` team. This takes precedence over other conditions like generated files (c), versioned directories (d), or model-specific paths (e).  

**Testable Condition:**  
When condition a is true (i.e., the path starts with `sdk/src/payments/` or `sdk/tests/payments/`), the correct label is **@example/payments**. If the submitted label is not `@example/payments` in such cases, it is incorrect.  

**Counterexample Check:**  
The example submission of `@example/quality` was rejected because all input paths satisfied condition a (e.g., `sdk/src/payments/v1/...`, `sdk/tests/payments/v2/...`). Thus, the correct label must be `@example/payments` when a is true, regardless of other conditions like generated files or `.py` extensions.  

**Unresolved Alternatives:**  
If condition a is false (e.g., paths not starting with `payments`), other rules (e.g., `generated` files for tooling, `v2` for versioning) may apply, but these are not resolved here.

## CO07-004



The skill is:  
**If a file path starts with `sdk/src/` or `sdk/tests/` and the immediate next directory is `payments`, assign it to `@example/payments`. If the path starts with `sdk/tests/` and contains `generated` or `models` directories, assign to `@example/sdk-tooling`. If the filename ends with `.py` and contains a `generated` directory, assign to `@example/core`. Otherwise, default to `@example/quality`.**  

This rule prioritizes `payments` for files directly under `sdk/src/payments/` or `sdk/tests/payments/`, `sdk-tooling` for test files with `generated`/`models` in `sdk/tests/`, and `core` for `.py` files with `generated` in non-test contexts. The example submission of `@example/sdk-tooling` for a `payments`-rooted path was incorrect because `payments` takes precedence.

## CO07-005



**Skill:** If the path starts with `sdk/tests/` (b is true) and the directory immediately after is `payments` (a is true), assign the team `@example/core`. This rule applies to test files within the `payments` module, indicating that test infrastructure for this module is owned by the core team. 

**Testable Condition:**  
When `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`) **AND** `b` (path starts with `sdk/tests/`) is true, the submitted label `@example/core` is correct. Rejection would only apply if the label differs from `@example/core` under these conditions.

## CO07-006



The skill is: **If a file path contains both "generated" and "models" directories, assign it to @example/payments. Otherwise, check if it starts with "sdk/tests/" for @example/quality, or "sdk/src/payments/" for @example/payments. If none, default to @example/core.**

**Testable condition:**  
If a file path includes both "generated" (c) and "models" (e) directories, and the submitted label is @example/payments, predict correctness as true. If the label is @example/sdk-tooling, reject it.

## CO07-007



**Revised Skill:**  
The target label is `@example/quality`. The condition is: **if the directory immediately after `sdk/src/` or `sdk/tests/` is not `payments` (i.e., condition `a` is false)**, assign `@example/quality`.  

**Predicted Correctness:**  
- **True** for all cases where the path starts with `sdk/src/` or `sdk/tests/` and is not under `payments` (e.g., `sdk/src/orders/v2/...`, `sdk/tests/orders/v1/...`).  
- **False** for paths under `sdk/src/payments/` or `sdk/tests/payments/` (where `a` is true).  

**Rationale:**  
The in_bucket records and cross_feedback examples confirm that paths in `sdk/src/` or `sdk/tests/` (regardless of other directory components like `v2`, `generated`, or `models`) are labeled `@example/quality` if they are **not** under `payments`. The presence of other conditions (e.g., `generated`, `models`) does not override this rule in the observed cases. The original rule’s restriction to only `sdk/tests/` paths was incomplete, as `sdk/src/` paths with `a` false also belong to `@example/quality`.  

**Uncertainties:**  
- The rule does not account for cases where other conditions (e.g., `c`, `d`, `e`, `f`) might override this labeling. However, no such examples were observed in the provided data.  
- Paths in `sdk/src/` or `sdk/tests/` under `payments` (where `a` is true) are explicitly excluded, but other labels (e.g., `@example/core`) are not addressed here.
