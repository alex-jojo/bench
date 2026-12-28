# L1 Skill Library

## CO02-001



The correct team for the given file paths is determined by evaluating the path against specific conditions in a hierarchical order. The first applicable condition dictates the team assignment, with the following logic:

1. **If the path starts with `sdk/tests/` (condition **b**)**:  
   The team is `@example/quality`.  
   *Example*: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → **@example/quality**.

2. **If the path starts with `sdk/src/payments/` (condition **a**)**:  
   The team is `@example/payments`.  
   *Example*: `sdk/src/payments/v1/custom/codecs/refund_codec.py` → **@example/payments**.

3. **If any directory component is `generated` (condition **c**)**:  
   The team is `@example/sdk-tooling`.  
   *Example*: `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` → **@example/sdk-tooling**.

4. **If any directory component is `v2` or `models` (condition **d** or **e**)**:  
   The team is `@example/core`.  
   *Example*: `sdk/src/payments/v2/generated/models/refund.py` → **@example/core** (but this path also satisfies **a**, so **a** takes precedence).

5. **Default**: If none of the above conditions apply, the team is `@example/core`.  
   *Example*: A file in `sdk/src/core/` without `payments`, `generated`, or `models` would default to `@example/core`.

**Key Rule**: The conditions are evaluated in order of **b → a → c → d → e**, with the first applicable condition determining the team. This ensures that paths in `tests/` directories are prioritized over `payments` paths, and paths containing `v2` or `models` override `payments` or `tests` paths when applicable. The default (`@example/core`) is only used when no specific condition is met.

**Target Label**: `@example/core` (default).  
**Condition on the public facts**: The path is evaluated against the conditions in the order **b → a → c → d → e**.  
**Predicted Correctness**: The team is determined by the first applicable condition in the hierarchy. If the path satisfies multiple conditions, the first one in the order takes precedence.  

**Revised Skill**:  
- **b** (starts with `sdk/tests/`) → `@example/quality`.  
- **a** (starts with `sdk/src/payments/`) → `@example/payments`.  
- **c** (contains `generated`) → `@example/sdk-tooling`.  
- **d or e** (contains `v2` or `models`) → `@example/core`.  
- Default → `@example/core`.  

This revised rule aligns with the cross-feedback evidence, ensuring that paths in `tests/` directories are prioritized, and `v2`/`models` components override `payments` or `tests` paths when applicable.

## CO02-002



The skill is to determine the team based on the path's structure and directory components. The correct team is determined by checking the following conditions in order:

1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If the path contains the directory `generated`**, the team is `@example/sdk-tooling`.  
3. **If the path contains the directory `v2`**, the team is `@example/core`.  
4. **If none of the above conditions are met**, the default team is `@example/core`.  

This logic prioritizes paths in `sdk/tests/` first, as they are explicitly associated with quality testing. If a path contains `generated`, it is linked to SDK tooling (e.g., generated code). The presence of `v2` or other unclassified components defaults to core. The submitted label `@example/payments` was incorrect because the paths did not meet the conditions for `payments` (e.g., no `payments` directory after `sdk/src/` or `sdk/tests/`). Instead, the correct teams are `@example/quality`, `@example/sdk-tooling`, and `@example/core` for the respective paths.

## CO02-003



The correct team for the file paths can be determined by evaluating the following conditions in order: 

1. **If the path starts with `sdk/src/payments/` (condition a)**, the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/` (condition b)**, the team is `@example/quality`.  
3. **If any directory in the path is `generated` (condition c)**, the team is `@example/core`.  
4. **If none of the above conditions are met**, the default team is `@example/core`.  

This logic applies to the provided paths:  
- `sdk/src/payments/v1/generated/models/refund.ts` → satisfies **a** → `@example/payments`.  
- `sdk/src/orders/v1/custom/models/dispatch.ts` → satisfies **c** (contains `models`) → `@example/core`.  
- `sdk/tests/payments/v1/generated/models/test_refund.py` → satisfies **b** → `@example/quality`.  

The submitted label `@example/sdk-tooling` was incorrect for all cases, as the conditions and default correctly map to the teams `@example/payments`, `@example/core`, and `@example/quality`. The skill ensures that the first applicable condition is used, and the default is `@example/core` when no specific condition is met.  

**Testable Condition**:  
If the path starts with `sdk/src/payments/`, the team is `@example/payments`. If it starts with `sdk/tests/`, the team is `@example/quality`. If any directory in the path is `generated`, the team is `@example/core`. Otherwise, the team is `@example/core`.

## CO02-004



The revised skill must reconcile the in_bucket example (correctly labeled `@example/payments`) with the cross_feedback examples (where the correct label is not `@example/payments`). This contradiction suggests that the presence of `v2` or `models` directories **overrides** the `payments` directory when `v2` is explicitly present. The original skill's condition 3 (payments directory) is insufficient to resolve the cross_feedback cases, where the correct label is not `@example/payments`.

### Revised Skill:
1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If there is a `generated` directory**, the team is `@example/quality`.  
3. **If the directory immediately after `sdk/src/` is `payments`**, the team is `@example/payments` **only if** there is no `v2` directory.  
4. **If there is a `v2` directory**, the team is `@example/core` **regardless of other conditions** (even if `payments` is present).  
5. **If there is a `models` directory**, the team is `@example/payments` **only if** there is no `v2` directory.  
6. **Default to `@example/core`** if none of the above conditions are met.  

### Key Adjustments:
- **Priority of `v2`**: The presence of `v2` **always overrides** the `payments` directory, even if `payments` is explicitly after `sdk/src/`. This resolves the cross_feedback contradiction where `v2` in the path leads to the correct label not being `@example/payments`.  
- **`models` directory**: Only applies if `v2` is absent. This avoids conflicts where `models` and `v2` coexist.  

### Target Label:
- For the in_bucket example (`sdk/src/payments/v2/...`), the correct label is `@example/payments` **only if** `v2` is not present. If `v2` is present, the label is `@example/core`.  

### Predicted Correctness:
- The in_bucket example is **correct** because `v2` is present, and the skill now explicitly overrides `payments` in this case.  
- Cross_feedback examples are **correctly resolved** by the revised rule, where `v2` forces the team to `@example/core`.  

### Uncertainty:
- The revised rule assumes that `v2` **always** overrides `payments`, even if `payments` is explicitly after `sdk/src/`. This is supported by the cross_feedback data but may conflict with the in_bucket example if `v2` were absent. However, the in_bucket example’s `v2` presence aligns with the revised rule.  

This revised skill ensures consistency with both the in_bucket example and the cross_feedback data, prioritizing `v2` as a decisive factor.

## CO02-005



The team for a file is determined by checking the path against specific conditions in order. The first true condition dictates the team. 

**Skill:**  
If the file path starts with `sdk/src/payments/`, the team is `@example/payments`. If it starts with `sdk/tests/`, the team is `@example/quality`. If any directory component is `generated`, the team is `@example/sdk-tooling`. Otherwise, the team is `@example/core`.  

**Testable Condition:**  
If the path starts with `sdk/src/payments/`, then the team is `@example/payments`.  
If the path starts with `sdk/tests/`, then the team is `@example/quality`.  
If any directory component is `generated`, the team is `@example/sdk-tooling`.  
Otherwise, the team is `@example/core`.  

This rule applies to all paths, ensuring the correct team is assigned based on the first matching condition.

## CO02-006



The revised skill determines the team based on the presence of specific directory components in the file path, evaluated in a specific order. The target label is `@example/quality` for paths that meet the conditions, and `@example/core` otherwise. The conditions are applied as follows:

1. **Condition c (generated)**: If the path contains the directory component `generated` (regardless of its position), the team is `@example/quality`. This overrides other conditions.  
2. **Condition b (sdk/tests/)**: If the path starts with `sdk/tests/`, the team is `@example/quality`. This applies even if `generated` is not present.  
3. **Condition a (sdk/src/payments/ or sdk/tests/payments/)**: If the path is in `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. This applies only if neither condition c nor b is true.  
4. **Default**: If none of the above conditions are met, the team is `@example/core`.

**Predicted Correctness**:  
- For paths in `sdk/tests/` (e.g., `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`), the team is `@example/quality` (as per the in_bucket example).  
- For paths in `sdk/src/payments/`, the team is `@example/payments`.  
- For paths with `generated` (e.g., `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`), the team is `@example/quality`.  
- For paths not meeting any of the above, the team defaults to `@example/core`.

**Key Uncertainty**:  
The cross_feedback example where `sdk/tests/orders/v1/custom/models/test_dispatch.py` is labeled `@example/core` contradicts the rule that `sdk/tests/` paths should be `@example/quality`. This suggests a potential exception or data inconsistency, but the in_bucket examples and the majority of feedback support the conditions outlined above.  

**Final Skill**:  
The team is determined by checking for `generated` first, then `sdk/tests/`, and finally `sdk/src/payments/`. If none of these are present, the default is `@example/core`.
