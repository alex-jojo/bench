# L1 Skill Library

## CO02-001



The correct team for the given file paths is determined by evaluating the path against specific conditions in a hierarchical order. The first applicable condition dictates the team assignment, with the following logic:

1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**)**:  
   The team is `@example/payments`.  
   *Example*: `sdk/src/payments/v2/generated/models/refund.py` → **@example/payments**.

2. **If the path starts with `sdk/tests/` (condition **b**)**:  
   The team is `@example/quality`.  
   *Example*: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → **@example/quality**.

3. **If any directory component is `generated` (condition **c**)**:  
   The team is `@example/sdk-tooling`.  
   *Example*: `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` → **@example/sdk-tooling**.

4. **If any directory component is `v2` (condition **d**)**:  
   The team is `@example/core`.  
   *Example*: `sdk/src/payments/v2/generated/models/refund.py` → **@example/core** (but this path also satisfies **a**, so **a** takes precedence).

5. **If any directory component is `models` (condition **e**)**:  
   The team is `@example/core`.  
   *Example*: `sdk/src/payments/v2/generated/models/refund.py` → **@example/core** (again, **a** takes precedence).

6. **Default**: If none of the above conditions apply, the team is `@example/core`.  
   *Example*: A file in `sdk/src/core/` without `payments`, `generated`, or `models` would default to `@example/core`.

**Key Rule**: The conditions are evaluated in order of **a → b → c → d → e**, with the first applicable condition determining the team. This ensures that paths in `payments` directories (e.g., `sdk/src/payments/`) are prioritized over other conditions like `generated` or `v2`. The default (`@example/core`) is only used when no specific condition is met. 

**Testable Condition**:  
If the path satisfies **a** (i.e., starts with `sdk/src/payments/` or `sdk/tests/payments/`), assign `@example/payments`. Otherwise, if it satisfies **b** (starts with `sdk/tests/`), assign `@example/quality`. If it contains `generated` as a directory, assign `@example/sdk-tooling`. If it contains `v2` or `models`, assign `@example/core`. Otherwise, default to `@example/core`.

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



The correct team for the file path `sdk/src/payments/v2/custom/models/refund.py` is determined by the presence of the `v2` directory in the path. According to the problem's conditions, the three conditions are evaluated in order. However, the example provided indicates that the correct label is `@example/core`, which suggests that the presence of the `v2` directory (condition d) takes precedence over the `payments` directory (condition a). This implies that the team is determined by the presence of `v2` in the directory structure, overriding the initial condition. Thus, the skill is: if the path contains a directory named `v2` at any depth, the team is `@example/core`. 

**Skill:**  
If the file path contains a directory named `v2` at any depth, the team is `@example/core`. This overrides the initial condition of the directory after `sdk/src/` being `payments`.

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



The skill is that when a file path in the `sdk/tests/` directory contains the `generated` directory component (regardless of its position in the path), the team is `@example/quality`. This is supported by the example where paths like `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` and `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` are correctly labeled as `@example/quality`, even though they also include `payments` or `orders` directories. The presence of `generated` in the path overrides other conditions, indicating a specific team ownership for generated code tests. 

**Testable Condition:**  
If the path contains a directory component exactly `generated` (condition c), then the team is `@example/quality`. This applies even if other conditions (like `a` or `d`) are also true, as the first true condition in the evaluation order is used. If no such component exists, the default team is `@example/core`.
