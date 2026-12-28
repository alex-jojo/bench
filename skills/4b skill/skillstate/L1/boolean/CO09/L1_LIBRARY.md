# L1 Skill Library

## CO09-001



The reusable skill is to determine the team based on the following prioritized conditions:  
1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If the path contains any directory named `generated`, `v2`, or `models` (at any depth)**, the team is `@example/sdk-tooling`.  
3. **If the directory immediately after `sdk/src/` is `payments`**, the team is `@example/payments`.  
4. **Otherwise**, the default team is `@example/core`.  

This rule prioritizes `sdk/tests/` first, then checks for `generated`, `v2`, or `models`, followed by `payments` in the `sdk/src/` hierarchy. The default applies only when none of these conditions are met.  

**Testable Condition**:  
If the path starts with `sdk/tests/`, then the team is `@example/quality`.  
If the path contains `generated`, `v2`, or `models` in any directory, the team is `@example/sdk-tooling`.  
If the directory after `sdk/src/` is `payments`, the team is `@example/payments`.  
Otherwise, the team is `@example/core`.  

This logic aligns with the example paths:  
- `sdk/src/orders/v1/generated/models/dispatch.py` → `@example/sdk-tooling` (due to `generated`).  
- `sdk/tests/orders/v2/custom/models/test_dispatch.py` → `@example/quality` (due to `sdk/tests/`).

## CO09-002



The correct team for the given file paths is determined by evaluating the path structure against specific conditions. The key rule is: **if the path starts with `sdk/tests/`, the team is `@example/quality`**. If not, check for the presence of any of the directories `generated`, `v2`, or `models` in the path (at any depth). If such a directory exists, the team is `@example/sdk-tooling`. If none of these conditions apply, the default team is `@example/core`. 

This rule aligns with the provided examples, where paths in `sdk/tests/` (e.g., `sdk/tests/orders/v2/...`) are assigned to `@example/quality`, while paths containing `v2` or `models` (e.g., `sdk/src/orders/v2/...`, `sdk/src/orders/models/...`) are assigned to `@example/sdk-tooling`. The submitted label `@example/payments` was incorrect because none of the paths met the `a` condition (directory after `sdk/src/` or `sdk/tests/` is `payments`). 

**Testable Condition**:  
If the path starts with `sdk/tests/`, assign `@example/quality`. Else, if any of the directories `generated`, `v2`, or `models` appear in the path (at any depth), assign `@example/sdk-tooling`. Otherwise, assign `@example/core`.

## CO09-003



The skill is: **If the file path contains a directory named "generated," assign the team "@example/sdk-tooling."**  

**Rationale:**  
- Both files in the example include the "generated" directory component (e.g., `sdk/tests/payments/v2/generated/models/`).  
- The submitted label was "@example/quality" (incorrect), but the presence of "generated" suggests the file is part of generated code, which is typically managed by the SDK tooling team.  
- The "generated" directory is a strong indicator of tooling-generated content, aligning with the "@example/sdk-tooling" label.  
- This rule rejects the "quality" label in cases where "generated" is present, as the file is not a test or quality concern but a tooling artifact.  

**Testable Condition:**  
If the path contains a directory named "generated" (condition c), then the team is "@example/sdk-tooling." Otherwise, apply the default rules (e.g., "payments" for `sdk/src/payments/` or `sdk/tests/payments/`).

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



The skill is to determine the team based on the directory structure of the file path. The primary condition is whether the path contains a directory named "payments" immediately after `sdk/src/` or `sdk/tests/`. If this is true, the file belongs to the `@example/payments` team. If not, further checks are required, but in the provided examples, all paths satisfy this condition, confirming the label. 

**Testable Condition:**  
If the directory immediately following `sdk/src/` or `sdk/tests/` is exactly `payments`, then the team is `@example/payments`. Otherwise, evaluate subsequent conditions (e.g., starting with `sdk/tests/`, containing `generated`, `v2`, or `models`, or filename ending with `.py`). 

This rule aligns with the examples where all paths meet the `payments` directory condition, ensuring the correct label.

## CO09-007



The skill is that any file path starting with `sdk/tests/` should be assigned to the `@example/quality` team. 

**Testable Condition:**  
If the path starts with `sdk/tests/` (condition b), then the team is `@example/quality`. This applies regardless of other directory components like `v2`, `generated`, or `models`, as the presence of `sdk/tests/` takes precedence in the evaluation order. 

**Rationale:**  
The example trajectories confirm that paths in `sdk/tests/` (e.g., `sdk/tests/orders/v2/generated/models/dispatch.test.ts`) are correctly labeled as `@example/quality`. This aligns with the rule that `sdk/tests/` paths directly map to the `quality` team, overriding other potential conditions (e.g., `generated`, `models`, or `v2`). The default team (`@example/core`) is not triggered here, as the `sdk/tests/` prefix satisfies condition b unambiguously. 

**Counterexample Consideration:**  
If a file path were in `sdk/tests/` but also contained `generated` or `models` directories, the rule still holds—`sdk/tests/` takes priority, ensuring consistency. This avoids ambiguity in team assignment for test-related files.

## CO09-008



The skill is that if a file's path contains a directory component named `generated`, the team is `@example/sdk-tooling`. This is determined by checking for the presence of `generated` in any directory level of the path, which overrides other conditions like `tests` or `payments` if they also apply. 

**Testable Condition:**  
If any directory component in the path is exactly `generated`, then the team is `@example/sdk-tooling`. This rule prioritizes the `generated` directory component over other conditions (e.g., `tests` or `payments`) when evaluating the team ownership. 

**Example Validation:**  
- `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `generated` in the path → `@example/sdk-tooling`.  
- `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` → `generated` in the path → `@example/sdk-tooling`.  

This rule aligns with the observed correct label in the provided example, ensuring consistency across paths containing `generated` in their directory structure.
