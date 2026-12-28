# L1 Skill Library

## CO06-001



The correct team for the given paths is determined by checking the presence of specific directory structures. If the path starts with `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/` but not `sdk/tests/payments/`, the team is `@example/quality`. If any of the directories `generated`, `v2`, or `models` appear in the path (regardless of depth), the team is `@example/sdk-tooling`. If none of these conditions apply, the default is `@example/core`. 

**Testable Condition**:  
If the path starts with `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/` but not `sdk/tests/payments/`, the team is `@example/quality`. If any directory component is `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. Otherwise, the team is `@example/core`.  

This logic aligns with the provided examples and ensures consistent classification based on the structure of the file paths.

## CO06-002



The skill is to determine the team based on the presence of specific directory components in the file path. If the path contains the directory `generated` (c), the team is `@example/sdk-tooling`. If the path contains `v2` (d), the team is `@example/core`. If the path starts with `sdk/tests/payments` (b), the team is `@example/quality`. Otherwise, the team is determined by the filename's extension (f), which defaults to `@example/core`. This prioritizes `generated` and `v2` over `tests/payments` in cases where the correct label is false. 

**Testable Condition:**  
If the path contains `generated` (c), the team is `@example/sdk-tooling`. If it contains `v2` (d), the team is `@example/core`. If it starts with `sdk/tests/payments` (b), the team is `@example/quality`. Otherwise, the team is `@example/core` (default).

## CO06-003



The correct team for the given paths can be determined by evaluating the conditions in order. For the second path (`sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`), the directory after `sdk/tests/` is exactly `payments`, satisfying condition **a**. This directly maps to the `@example/payments` team. For the first path (`sdk/src/orders/v2/generated/models/dispatch.py`), the presence of `generated` in the directory (condition **c**) indicates the team should be `@example/sdk-tooling` or `@example/core`. However, the example shows that the submitted label `@example/quality` was incorrect, implying that the correct team for the first path is not `@example/quality`. 

**Skill:** If a path starts with `sdk/tests/payments/` (condition **a**), the team is `@example/payments`. If a directory contains `generated` (condition **c**), the team is `@example/sdk-tooling`. If none of the conditions apply, the default is `@example/core`. This ensures consistency across paths by prioritizing the most specific condition (e.g., `payments` over `generated`).

## CO06-004



The correct team for a file path is determined by the following conditions, evaluated in order:

1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`**, the team is `@example/payments`.  
   *Example: `sdk/src/payments/v2/generated/codecs/refund_codec.py` → `@example/payments`.*

2. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
   *Example: `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` → `@example/quality`.*

3. **If any of the directories `generated`, `v2`, or `models` appear in the path (at any depth)**, the team is `@example/core`.  
   *Example: `sdk/src/orders/v1/custom/models/dispatch.py` → `@example/core` (due to `models`).*

4. **Otherwise**, the team is `@example/sdk-tooling`.  
   *Example: A file in `sdk/src/orders/` without `generated`, `v2`, or `models` → `@example/sdk-tooling`.*

This logic aligns with the provided examples, where the submission `@example/sdk-tooling` was incorrect for the fourth path due to the presence of `models`. The conditions prioritize `payments` and `tests` directories first, then check for `generated`, `v2`, or `models`, and default to `sdk-tooling` when none apply.

## CO06-005



The correct team for a file path is determined by the following conditions:  
- **If the path starts with `sdk/tests/` (b)**, the team is `@example/core`.  
- **If the path contains the directory `generated` (c)**, the team is `@example/core`.  
- **If the path is in the `payments` directory (a)**, the team is `@example/payments`.  
- **Otherwise**, the team defaults to `@example/core`.  

This rule prioritizes `tests` (b) and `generated` (c) as strong indicators of `@example/core`, while `payments` (a) explicitly maps to `@example/payments`. All other cases default to `@example/core`.  

**Testable Condition**:  
If the path starts with `sdk/tests/` (b) **or** contains `generated` (c), the team is `@example/core`. If the path is in `payments` (a), the team is `@example/payments`. Otherwise, the team is `@example/core`.  

**Rejection**: This rule excludes `@example/core` only when the path is in `payments` (a) and no other conditions apply.

## CO06-006



The team is determined by the following conditions:  
If the path starts with `sdk/tests/payments/` (condition b), or the directory immediately after `sdk/src/` is `payments` (condition a), or any directory component is `v2` (condition d), then the team is `@example/payments`. Otherwise, the team is determined by the default.  

**Testable Condition**:  
If the path starts with `sdk/tests/payments/`, or the directory after `sdk/src/` is `payments`, or contains a directory component `v2`, then the team is `@example/payments`.  

This rule aligns with the observed correct answers for all four paths in the input, where the presence of `v2` in the first path, `payments` in the fourth path, and `tests/payments` in the second path all satisfy the conditions. The third path (under `orders/v2`) also satisfies the `v2` condition, confirming the rule.

## CO06-007



The correct skill is determined by evaluating the path's directory structure and filename. If the path contains the directory `v2` (regardless of depth), the team is assigned to `@example/sdk-tooling`. If the path starts with `sdk/tests/`, the team is `@example/quality`. Otherwise, the team defaults to `@example/payments` if the directory after `sdk/src/` is `payments`, or `@example/core` if the filename ends with `.py`. 

**Skill:**  
If the path contains a directory component `v2`, the team is `@example/sdk-tooling`. If the path starts with `sdk/tests/`, the team is `@example/quality`. Otherwise, if the directory after `sdk/src/` is `payments`, the team is `@example/payments`. If the filename ends with `.py`, the team is `@example/core`.
