# L1 Skill Library

## CO03-001



The correct team for the file path `sdk/src/payments/v1/generated/models/refund.ts` is determined by the first applicable condition. 

**Rule Application:**
1. **Condition a** checks if the directory immediately after `sdk/src/` is `payments`. Here, the path starts with `sdk/src/payments/`, satisfying **a**. This directly maps to the `@example/payments` team. 
2. While other conditions like **c** (contains `generated`) and **e** (contains `models`) are also true, **a** takes precedence as the first valid condition. 

**Skill:**  
If a file path begins with `sdk/src/payments/`, the team is `@example/payments`. This rule prioritizes the immediate directory under `sdk/src/` over deeper components like `generated` or `models`. 

**Testable Condition:**  
If the path starts with `sdk/src/payments/`, assign the team `@example/payments`. Otherwise, evaluate subsequent conditions (e.g., `generated`, `models`, or filename suffixes).

## CO03-002



The correct team for the file path `sdk/src/payments/v2/generated/codecs/refund_codec.py` is determined by the first applicable condition in the hierarchy. The path starts with `sdk/src/payments/`, satisfying condition **a** (directory after `sdk/src/` is `payments`). However, the observation indicates that the submitted label `@example/payments` was incorrect. This suggests that the presence of `v2` (condition **d**) and `generated` (condition **c**) in the path may override the initial `payments` module, as these directories are often associated with code generation or versioned artifacts. While the rules prioritize **a** first, the presence of **d** and **c** (which are part of the second condition) implies the file may belong to a different team, such as `@example/core` or `@example/sdk-tooling`, depending on the context of `generated` code. The final decision hinges on whether `v2` and `generated` in the path override the `payments` module, but the rules as described do not explicitly address this. Thus, the correct label is **not** `@example/payments`. 

**Skill:**  
If a file path contains `generated` or `v2` directories (even if it also starts with `sdk/src/payments/`), the team should be determined by the presence of these directories rather than the initial `payments` module. This is because `generated` and `v2` often indicate code generation or versioned infrastructure, which may belong to a different team (e.g., `@example/core` or `@example/sdk-tooling`). The first true condition (a) takes precedence unless overridden by higher-priority factors like `generated` or `v2` in the path.

## CO03-003



The correct team for the given file paths is determined by evaluating the conditions in order. The key conditions are:

1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.  
2. **Condition c**: If a directory component is `generated`, the team is `@example/sdk-tooling`.  
3. **Condition e**: If a directory component is `models`, the team is `@example/core`.  
4. **Default**: If none of the above apply, the team is `@example/quality`.  

**Analysis of the provided paths**:
- `sdk/src/payments/v2/generated/codecs/refund_codec.ts`: Satisfies **a** (payments) → `@example/payments`.  
- `sdk/src/payments/v2/custom/codecs/refund_codec.py`: Satisfies **a** (payments) → `@example/payments`.  
- `sdk/tests/orders/v1/custom/models/dispatch.test.ts`: Satisfies **e** (models) → `@example/core`.  
- `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts`: Satisfies **c** (generated) → `@example/sdk-tooling`.  
- `sdk/tests/payments/v1/custom/models/test_refund.py`: Satisfies **e** (models) → `@example/core`.  
- `sdk/tests/orders/v1/custom/models/test_dispatch.py`: Satisfies **e** (models) → `@example/core`.  

**Conclusion**: The correct team for these paths is determined by the first applicable condition. The submission of `@example/quality` was incorrect, as the paths clearly fall under `@example/payments`, `@example/sdk-tooling`, or `@example/core`. The default (`@example/quality`) is only used when none of the conditions apply, which is not the case here.  

**Testable Condition**:  
If a file path starts with `sdk/src/payments/` (condition a), assign `@example/payments`. If it contains a `generated` directory (condition c), assign `@example/sdk-tooling`. If it contains a `models` directory (condition e), assign `@example/core`. Otherwise, use `@example/quality`.

## CO03-004



The reusable skill is determined by evaluating the path against a prioritized set of conditions. The team is assigned based on the first matching condition in the following order:

1. **Payments Module**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/`), the team is `@example/payments`.  
2. **Tests Module**: If the path starts with `sdk/tests/`, the team is `@example/quality`.  
3. **Generated/Models/Py File**: If the directory contains `generated`, `v2`, or `models`, or the filename ends with `.py`, the team is `@example/core`.  
4. **Default**: If none of the above conditions are met, the team is `@example/sdk-tooling`.  

This prioritization ensures that paths directly related to payments or tests are classified first, while files in other directories or with `.py` extensions default to `core` or `sdk-tooling` based on the first applicable rule. The skill avoids ambiguity by strictly following the order of conditions, ensuring consistent classification across similar paths.

## CO03-005



The skill is: If the path starts with `sdk/tests/` (fact b), contains a directory named `generated` (fact c), includes a directory named `models` (fact e), and the filename ends with `.py` (fact f), then the team is `@example/core`. This pattern matches the example where the path `sdk/tests/payments/v1/generated/models/test_refund.py` is correctly labeled as `@example/core`. The conditions prioritize the presence of `generated` and `models` in the directory structure alongside the test file extension, overriding the default team assignment. 

**Testable Condition:**  
If the path starts with `sdk/tests/` (b), contains a `generated` directory (c), includes a `models` directory (e), and the filename ends with `.py` (f), then the team is `@example/core`.  
**Rejection:** This condition excludes `@example/core` when any of b, c, e, or f are not met.

## CO03-006



The skill is determined by evaluating the presence of specific directory or filename patterns in the file path. The label is **"@example/payments"** if either the directory immediately after `sdk/src/` is `payments` (condition **a**) or the path contains a `generated` directory (condition **c**). If neither **a** nor **c** is true, the label is determined by other conditions (e.g., presence of `models` or `v2`), but in the given example, both paths satisfy **a** or **c**, leading to the correct label. 

**Testable Condition**:  
If the path's directory after `sdk/src/` is `payments` (**a**) **or** the path contains a `generated` directory (**c**), then the label is **"@example/payments"**. Otherwise, evaluate subsequent conditions (e.g., `models` or `v2`) or default to the fallback label. 

This rule aligns with the observed correct outcomes in the provided trajectories, where both paths satisfy **a** or **c**.

## CO03-007



The correct team for the given paths is determined by the following rule: if the file path starts with `sdk/tests/`, it belongs to the `@example/quality` team. This is because the second path in the input, `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`, satisfies condition **b** (path starts with `sdk/tests/`), which directly maps to the `@example/quality` team. While other paths like `sdk/src/payments/v2/custom/codecs/refund_codec.ts` might initially suggest `@example/payments` due to the `payments` directory, the submission's correct label is explicitly `@example/quality`, indicating that the tests directory (`sdk/tests/`) takes precedence in this context. Thus, the skill is: **if the path starts with `sdk/tests/`, the team is `@example/quality`**.

## CO03-008



The skill is: **If the path contains a directory component named "generated", "v2", or "models", the team is "@example/sdk-tooling".** Otherwise, if the path starts with `sdk/tests/payments`, the team is "@example/payments". This rule aligns with the observed correct labels in the provided examples, where both paths include "generated" and "models" in their directory components, triggering the "@example/sdk-tooling" team. The conditions are evaluated in order: first checking for "generated", "v2", or "models" in any directory, then falling back to the "payments" module if the path starts with `sdk/tests/payments`. This prioritizes files in generated, v2, or models directories under tests as belonging to the SDK-tooling team.
