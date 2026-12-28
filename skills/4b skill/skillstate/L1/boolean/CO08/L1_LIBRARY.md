# L1 Skill Library

## CO08-001



The correct team for the provided file paths is determined by the following rule: **if the path starts with `sdk/tests/`, the team is `@example/quality`**. 

**Key reasoning:**  
- All three examples begin with `sdk/tests/`, satisfying condition **b** (path starts with `sdk/tests/`).  
- This directly maps to the label `@example/quality` per the rules, as condition **b** takes precedence over other conditions (e.g., `a`, `c`, `d`, or `e`).  
- The submitted label `@example/core` was incorrect because the path met condition **b**, which explicitly assigns the team to `@example/quality`.  

**Testable condition:**  
If the path starts with `sdk/tests/`, then the team is `@example/quality`. Otherwise, evaluate other conditions (e.g., `a`, `c`, `d`, or `e`). If none apply, default to `@example/core`.  

This rule aligns with the observed feedback and resolves the ambiguity in the examples.

## CO08-002



The correct team for the given paths is determined by evaluating the first applicable condition from a set of rules. The conditions prioritize checking for specific directory structures or file attributes. Here's the derived skill:

**Skill:**  
If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, the team is `@example/payments`. If the path contains a directory named `generated`, the team is `@example/sdk-tooling`. If the path contains a directory named `v2`, the team is `@example/core`. If the filename ends with `.py`, the team is `@example/core`. If none of these conditions are met, the default is `@example/core`.

**Explanation:**  
The paths provided in the input do not satisfy the conditions for `@example/quality` (as the submitted label was incorrect). The first path (`sdk/src/orders/v2/generated/codecs/dispatch_codec.py`) triggers the `generated` condition, mapping to `@example/sdk-tooling`. The second and third paths (`sdk/tests/payments/v1/...`) trigger the `payments` condition, but the correct label is false, suggesting the actual team is not `@example/payments`. The fourth path (`sdk/tests/orders/v1/...`) triggers the `tests` condition, but the correct label is false, implying the team is not `@example/quality`. The default team for unmet conditions is `@example/core`, which aligns with the observed feedback.

## CO08-003



The correct team for a file path is determined by the first matching condition among the following:

1. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**, the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
3. **If any directory component is `generated`**, the team is `@example/sdk-tooling`.  
4. **Otherwise**, the default team is `@example/core`.  

This rule prioritizes the presence of `payments` in the directory structure (specifically after `sdk/src/` or `sdk/tests/`) as the highest priority condition, followed by `sdk/tests/` as a prefix, then `generated` directories, and defaults to `core` if none apply.  

**Testable Condition**:  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, then the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`. If any directory component is `generated`, the team is `@example/sdk-tooling`. Otherwise, the team is `@example/core`.  

This rule aligns with the example paths and ensures consistency across the given observations.

## CO08-004



The skill is to determine the team based on the path's structure and specific conditions. If the path starts with `sdk/tests/` and the immediate directory after is `payments`, the team is `@example/payments`. If the path contains directories like `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. If none of these conditions are met, the default team is `@example/core`. This logic aligns with the example where the path `sdk/tests/payments/v2/generated/models/test_refund.py` falls under the default due to overlapping conditions, but the correct label was `@example/core`, indicating that the default is applied when no specific rule is triggered. 

**Testable Condition:**  
If the path starts with `sdk/tests/` and the directory immediately after is `payments`, then the team is `@example/payments`. If the path contains any of the directories `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. Otherwise, the team is `@example/core`.

## CO08-005



The skill is determined by evaluating the path against specific conditions. If the path starts with `sdk/tests/` (condition b) or the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), the team is `@example/payments`. If any directory in the path is named `generated` (condition c), the team is `@example/quality`. If none of these conditions are met, the default team is `@example/payments`. This ensures that paths related to payments or tests are prioritized, while generated directories are classified under quality. 

**Testable Condition:**  
If the path starts with `sdk/tests/` (b) or the directory after `sdk/src/` or `sdk/tests/` is `payments` (a), then the team is `@example/payments`. If any directory is `generated` (c), the team is `@example/quality`. Otherwise, the team is `@example/payments`.

## CO08-006



The skill is: **If the path contains a directory named "generated", the team is "@example/quality"**. 

This is derived from the example where the third path includes "generated" in its directory structure, and the correct label is "@example/quality". While the first two paths do not contain "generated", the shared correct label across all three paths suggests that the presence of "generated" (condition c) overrides other potential conditions like "payments" (condition a). Thus, the presence of "generated" in any directory component determines the team as "@example/quality".

## CO08-007



The skill is that if the file path contains any of the directories **"generated"**, **"v2"**, or **"models"** at any depth, the team is **@example/sdk-tooling**. If the path starts with **"sdk/tests/"**, the team is **@example/quality**. If the directory immediately after **"sdk/src/"** is **"payments"**, the team is **@example/payments**. Otherwise, the default team is **@example/core**. 

This rule is validated by the example where both paths include **"models"** (triggering sdk-tooling) and **"generated"** (also triggering sdk-tooling), aligning with the correct label. The conditions are evaluated in order, ensuring that the first applicable rule determines the team.
