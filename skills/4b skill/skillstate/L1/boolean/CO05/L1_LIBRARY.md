# L1 Skill Library

## CO05-001



The correct team for a file path is determined by evaluating the following conditions in order:  
1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`**, the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/` and contains a directory named `generated`**, the team is `@example/quality`.  
3. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
4. **Otherwise**, the default is `@example/core`.  

This rule prioritizes the presence of `payments` in the directory structure over other conditions. For example:  
- `sdk/tests/payments/...` → `@example/payments` (a is true).  
- `sdk/tests/orders/v2/generated/...` → `@example/quality` (b and c are true).  
- `sdk/tests/payments/v1/generated/...` → `@example/payments` (a is true).  

The submitted label `@example/core` was incorrect because the conditions `a` or `b`/`c` were met, which override the default. This skill rejects `@example/core` when the path aligns with `a`, `b`, or `c`.

## CO05-002



The correct team for the file path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` is determined by evaluating the conditions in order. The path starts with `sdk/src/payments/`, satisfying condition **a** (the directory immediately after `sdk/src/` is `payments`). This would typically map to the team `@example/payments`. However, the submission `@example/payments` was marked as incorrect, implying that the correct team is not `@example/payments`. 

This contradiction suggests that the presence of other directories (`v2`, `generated`) in the path may override the initial condition **a**. However, according to the rules, condition **a** is checked first and takes precedence. The only plausible explanation is that the team is determined by the presence of **c** (generated), **d** (v2), or **e** (models) in the path, even if **a** is also true. This would mean the team is `@example/sdk-tooling` due to the `generated` directory. 

Thus, the skill is: **If the file path contains `generated`, `v2`, or `models` in any directory (regardless of other conditions), the team is `@example/sdk-tooling`**. This aligns with the example where the correct answer is not `@example/payments`, indicating that the presence of `generated` overrides the initial `payments` condition. 

**Testable Condition**:  
If the file path contains a directory named `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments/`, the team is `@example/payments`. If none of the above, the team is `@example/core`.

## CO05-003



The correct team for the file path `sdk/tests/payments/v2/generated/models/test_refund.py` is determined by the first applicable condition. The path starts with `sdk/tests/`, satisfying **condition b**, which maps to the `@example/quality` team. However, the example explicitly states that this submission is incorrect, indicating that the correct team is not `@example/quality`. 

To resolve this, we must evaluate the conditions in order. The directory immediately after `sdk/tests/` is `payments`, satisfying **condition a**, which maps to `@example/payments`. This contradicts the example's feedback, suggesting a potential misalignment in the conditions or their mappings. 

A testable condition is: **If the path starts with `sdk/tests/` and the directory immediately after `sdk/tests/` is `payments`, then the team is `@example/payments`.** This aligns with the path's structure but conflicts with the example's feedback. Further clarification is needed to reconcile this discrepancy. 

**Skill:** If the file path starts with `sdk/tests/` and the directory immediately after `sdk/tests/` is `payments`, assign the team `@example/payments`. Otherwise, use the default team.

## CO05-004



The correct team for a file path is determined by evaluating the following conditions in order:  
1. **a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.  
2. **c**: If there is a directory named `generated` anywhere in the path, the team is `@example/quality`.  
3. **d**: If there is a directory named `v2` anywhere in the path, the team is `@example/core`.  
4. **Default**: If none of the above conditions are met, the team is `@example/core`.  

This rule prioritizes `payments` (a) first, then `generated` (c), then `v2` (d), and defaults to `core` if none apply. The submitted label `@example/sdk-tooling` is invalid for all paths in the example, as the correct team is determined by the first matching condition.

## CO05-005



The skill is determined by evaluating the path against specific conditions. If the path contains a directory component `models` (e), the team is assigned to `@example/core`. If not, check for `generated` (c) or `v2` (d), but in the provided examples, all paths include `models`, leading to the default team `@example/core`. 

**Testable Condition:**  
If the path contains a directory component `models` (e), assign the team `@example/core`. Otherwise, use the default team `@example/core` if none of the other conditions (a, c, d) are met. 

**Rationale:**  
All provided paths include `models` as a directory component, triggering the `e` condition and mapping to `@example/core`. The absence of `payments`, `generated`, or `v2` in the paths further supports the default assignment. This rule aligns with the observed outcomes in the examples.

## CO05-006



The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is determined by the presence of the `v2` and `generated` directories, which are condition d and c, respectively. According to the rules, these directories trigger the team `@example/sdk-tooling`. However, the example provided indicates that the correct label is `@example/payments`, suggesting a possible contradiction. This discrepancy may arise from the specific context of the file's business purpose or deeper directory structure not captured by the current conditions. To resolve this, further clarification on the team assignment criteria is required. 

**Skill:**  
If a file path contains the `v2` directory (condition d) or the `generated` directory (condition c), the team is `@example/sdk-tooling`. If the path starts with `sdk/tests/` (condition b) and the filename ends with `.py` (condition f), the team is `@example/core`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), the team is `@example/payments`. Otherwise, the team is `@example/quality`.

## CO05-007



The skill is: **If the path starts with `sdk/tests/`, the team is `@example/quality`**. 

**Rationale:**  
The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` satisfies condition **b** (starts with `sdk/tests/`), which directly maps to the default label `@example/quality`. While other conditions like `generated` (c) or `models` (e) are present, the priority rules ensure that condition **b** is evaluated first. Since it is true, the label is determined by its default, confirming the correctness of `@example/quality` in this case. 

**Testable Condition:**  
If the path starts with `sdk/tests/`, then the team is `@example/quality`. This rule applies regardless of other directory components or file extensions.

## CO05-008



The skill is: **If the file path contains any directory named "generated", "v2", or "models" at any depth, the team is "@example/sdk-tooling". Otherwise, if the path starts with "sdk/tests/", the team is "@example/quality". If the directory immediately after "sdk/src/" or "sdk/tests/" is "payments", the team is "@example/payments". Otherwise, the default is "@example/core".**

This rule prioritizes checking for "generated", "v2", or "models" first, as these are explicitly linked to SDK tooling in the provided examples. The paths in the input all satisfy the first condition (containing "v2" or "models"), hence the correct label is "@example/sdk-tooling".
