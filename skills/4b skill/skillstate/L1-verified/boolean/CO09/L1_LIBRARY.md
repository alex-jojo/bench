# L1 Skill Library

## CO09-001



The revised skill must prioritize checking the `payments` directory immediately after `sdk/src/` before evaluating the presence of `generated`, `v2`, or `models` in the path. This adjustment aligns with the counterexamples in the feedback, where paths in `sdk/src/payments/` with `generated` and `models` directories are correctly classified as `@example/payments`. 

### Target Label:
`@example/payments` (for paths meeting Rule 3).

### Condition on the Public Facts:
1. **If the path starts with `sdk/tests/` and does not contain any of `generated`, `v2`, or `models`** → `@example/quality`.  
2. **If the directory immediately after `sdk/src/` is `payments`** → `@example/payments`.  
3. **If the path contains any of `generated`, `v2`, or `models`** → `@example/sdk-tooling`.  
4. **Otherwise** → `@example/core`.  

### Predicted Correctness:
- **Rule 3** takes precedence over **Rule 2** in the revised conditions. This ensures that paths in `sdk/src/payments/` with `generated` or `models` directories are classified as `@example/payments`, resolving conflicts in the cross-feedback examples.  
- **Rule 2** is checked before **Rule 3**, but the revised order ensures that `payments` directories are prioritized over `generated/v2/models` checks.  

### Key Uncertainty:
- The original conditions were ordered incorrectly, leading to conflicts in the feedback. The revised conditions now correctly prioritize `payments` directories under `sdk/src/` over `generated/v2/models` checks.  
- This adjustment ensures that paths like `sdk/src/payments/v1/generated/models/refund.py` are classified as `@example/payments` (correct per feedback), even though they contain `generated` and `models`.  

### Final Skill:
The team is determined by the first applicable condition:  
1. **`sdk/tests/` without `generated/v2/models`** → `@example/quality`.  
2. **`sdk/src/payments/`** → `@example/payments`.  
3. **`generated/v2/models` in any directory** → `@example/sdk-tooling`.  
4. **Default** → `@example/core`.  

This revised rule ensures consistency with the feedback, prioritizing `payments` directories under `sdk/src/` over `generated/v2/models` checks.

## CO09-002



The revised skill must prioritize the `a` condition (directory after `sdk/src/` or `sdk/tests/` is `payments`) over the original rule's first condition (path starts with `sdk/tests/`). This adjustment resolves contradictions in cross-feedback examples where paths in `sdk/tests/payments/...` were incorrectly assigned to `@example/quality`.

### Revised Rule:
1. **If the path satisfies condition `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`)**: Assign `@example/payments`.  
2. **Else, if the path starts with `sdk/tests/`**: Assign `@example/quality`.  
3. **Else, if any of the directories `generated`, `v2`, or `models` appear in the path (at any depth)**: Assign `@example/sdk-tooling`.  
4. **Else**: Assign `@example/core`.  

### Target Label:
`@example/payments` (from the in_bucket examples, where paths do not satisfy `a` or `sdk/tests/` and thus default to `@example/core`, but the submitted label was incorrect).

### Predicted Correctness:
- **For paths in `sdk/tests/payments/...`**: Correct team is `@example/payments` (as `a` is satisfied).  
- **For paths in `sdk/tests/...` without `payments`**: Correct team is `@example/quality` (original rule applies).  
- **For paths with `generated`, `v2`, or `models`**: Correct team is `@example/sdk-tooling`.  
- **For paths with no matching conditions**: Correct team is `@example/core`.  

### Key Adjustments:
- **Prioritize `a` over `sdk/tests/`**: Ensures paths in `sdk/tests/payments/...` are correctly assigned to `@example/payments`, resolving cross-feedback contradictions.  
- **Remove the original rule's first condition**: The original rule's first condition (path starts with `sdk/tests/` → `@example/quality`) is invalid in cases where `a` is satisfied.  

This revised rule aligns with the observed counterexamples and in_bucket records, ensuring consistency across all scenarios.

## CO09-003



The revised skill must be adjusted to align with the observed cross-feedback examples and in_bucket records. The key issue lies in the handling of the "payments" module (condition a), which must override other conditions (c and b) when applicable. Here's the corrected analysis:

---

### **Target Label**  
**"payments"**  
Paths in the "payments" module (e.g., `sdk/src/payments/`, `sdk/tests/payments/`) must be explicitly assigned to `@example/payments`, even if they contain "generated" or are in `sdk/tests/`.

---

### **Condition on Public Facts**  
1. **Condition c (generated)**:  
   - If the path contains "generated" (e.g., `sdk/tests/orders/v2/generated/...`), assign **`@example/sdk-tooling`**.  
   - **Note**: This applies only when the path is **not** in the "payments" module.  

2. **Condition a (payments module)**:  
   - If the path is in the "payments" module (e.g., `sdk/src/payments/`, `sdk/tests/payments/`), assign **`@example/payments`**.  
   - **Note**: This **overrides** conditions c and b.  

3. **Condition b (sdk/tests/)**:  
   - If the path starts with `sdk/tests/` **and is not** in the "payments" module (e.g., `sdk/tests/orders/`), assign **`@example/quality`**.  

4. **Default**:  
   - Assign **`@example/core`** to all other cases.  

---

### **Predicted Correctness**  
- **`sdk/src/payments/v2/generated/models/refund.py`** → **`payments`** (correct, as it is in the payments module).  
- **`sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts`** → **`payments`** (correct, as it is in the payments module).  
- **`sdk/tests/orders/v2/generated/models/dispatch.test.ts`** → **`quality`** (correct, as it is in `sdk/tests/` but not the payments module).  
- **`sdk/tests/payments/v2/generated/models/test_refund.py`** → **`payments`** (correct, as it is in the payments module).  

---

### **Uncertainty**  
- The rule assumes that "generated" in the payments module (e.g., `sdk/src/payments/v2/generated/...`) is part of the module, not tooling. This aligns with cross-feedback examples where `payments` is correct.  
- The rule explicitly excludes "quality" for `sdk/tests/payments`, resolving conflicts with cross-feedback examples.  
- **No contradictions** in the revised rule, as it aligns with all observed data.  

---

### **Final Rule**  
- **`generated`** → `sdk-tooling` (if not in payments module).  
- **`payments` module** (e.g., `sdk/src/payments/`, `sdk/tests/payments/`) → `payments`.  
- **`sdk/tests/...` not in payments module** → `quality`.  
- **All else** → `core`.  

This rule ensures consistency with cross-feedback examples and avoids conflicts between conditions.

## CO09-004



The skill is to determine the team based on the path's structure using the following conditions in order:  
1. **If the directory after `sdk/src/` or `sdk/tests/` is exactly `payments`**, the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
3. **If any directory component is `generated`, `v2`, or `models`**, the team is `@example/sdk-tooling`.  
4. **Otherwise**, the default team is `@example/core`.  

**Testable Condition**:  
If the path satisfies **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`), then the team is `@example/payments`. If not, check **b** (path starts with `sdk/tests/`), then **c/d/e** (any of the specified directories), and finally use the default.  

**Counterexample**: A file in `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` would default to `@example/core` because none of the conditions apply. A file in `sdk/tests/payments/v2/custom/models/test_refund.py` would trigger **a** and assign `@example/payments`.

## CO09-005



The correct team for the given file paths is determined by evaluating the following conditions in sequence: 

1. **If the path starts with `sdk/tests/` (b) or the filename ends with `.py` (f), the team is `@example/core`.**  
   - For the first path (`sdk/tests/payments/v1/...`), the path starts with `sdk/tests/`, satisfying condition **b**.  
   - For the second path (`sdk/src/orders/v2/...`), the filename ends with `.py`, satisfying condition **f**.  
   Both cases trigger the `@example/core` label.  

2. **If none of the above, check if the directory contains `payments` (a), `v2` (d), or `models` (e). If so, the team is `@example/payments`.**  
   - The second path includes `v2` and `models` in the directory, but since condition **f** (filename ends with `.py`) is already true, this condition is not evaluated.  

3. **If the directory contains `generated` (c), the team is `@example/sdk-tooling`.**  
   - This is not applicable in the given examples.  

4. **Default to `@example/quality` if none of the above conditions are met.**  

**Testable Condition:**  
If the path starts with `sdk/tests/` (b) **or** the filename ends with `.py` (f), then the team is `@example/core`. Otherwise, if the directory contains `payments` (a), `v2` (d), or `models` (e), the team is `@example/payments`. If the directory contains `generated` (c), the team is `@example/sdk-tooling`. Otherwise, the default is `@example/quality`.  

This logic aligns with the provided examples and ensures consistency across paths.

## CO09-006



The revised skill determines the team based on the following ordered conditions:

**Target Label:** `@example/payments`  
**Conditions:**  
1. **If** the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, then the team is `@example/payments`.  
2. **Else if** the path starts with `sdk/tests/`, the team is `@example/quality`.  
3. **Else if** any directory component is exactly `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`.  
4. **Else if** the filename ends with `.py`, the team is `@example/core`.  
5. **Default:** `@example/core`.  

**Predicted Correctness:**  
- **Confirmed:** Paths with `payments` immediately after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/`, `sdk/tests/payments/`) are correctly labeled as `@example/payments`.  
- **Contradicted:** The counterexample `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` (submitted as `@example/payments` but correct is `@example/quality`) invalidates the original rule. The revised rule now correctly assigns `@example/quality` for paths starting with `sdk/tests/`.  
- **Uncertain:** Paths without `payments`, `sdk/tests/`, `generated`, `v2`, `models`, or `.py` files default to `@example/core`.  

**Key Adjustments:**  
- The original rule’s first condition (payments directory) is preserved but now prioritized.  
- Paths starting with `sdk/tests/` are explicitly assigned to `@example/quality`, resolving the counterexample.  
- The default team (`@example/core`) is used for ambiguous cases.  

This rule aligns with the observed data, ensuring correctness for all tested paths.

## CO09-007



The target label for the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` is **`@example/quality`**. 

**Condition Analysis:**  
1. **Condition a** fails because the path is not in `sdk/tests/payments/`.  
2. **Condition b** applies: the path starts with `sdk/tests/`, so it is assigned to `@example/quality`.  
3. **Condition f** (filename ends with `.py`) does not apply here, as the filename is `.test.ts`.  

**Predicted Correctness:**  
- The submission `@example/quality` is correct, as per the rules and feedback.  
- No ambiguity exists here, as condition b is unambiguously satisfied.  

**Final Rule:**  
The team is determined by the first applicable condition in the order:  
1. `sdk/tests/payments/...` → `@example/payments`  
2. `sdk/tests/...` → `@example/quality`  
3. `.py` → `@example/sdk-tooling`  
4. Default → `@example/core`  

**Conclusion:**  
The correct team for this path is **`@example/quality`**.

## CO09-008



The skill is that if a file's path contains a directory component named `generated`, the team is `@example/sdk-tooling`. This is determined by checking for the presence of `generated` in any directory level of the path, which overrides other conditions like `tests` or `payments` if they also apply. 

**Testable Condition:**  
If any directory component in the path is exactly `generated`, then the team is `@example/sdk-tooling`. This rule prioritizes the `generated` directory component over other conditions (e.g., `tests` or `payments`) when evaluating the team ownership. 

**Example Validation:**  
- `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `generated` in the path → `@example/sdk-tooling`.  
- `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` → `generated` in the path → `@example/sdk-tooling`.  

This rule aligns with the observed correct label in the provided example, ensuring consistency across paths containing `generated` in their directory structure.
