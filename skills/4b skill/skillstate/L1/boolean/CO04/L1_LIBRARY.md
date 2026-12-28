# L1 Skill Library

## CO04-001



The correct team for the provided file paths is determined by checking if the directory structure includes "payments" immediately after "sdk/src/" or "sdk/tests/". Both paths (`sdk/src/payments/...` and `sdk/tests/payments/...`) satisfy this condition, which maps to the `@example/payments` team. The submitted label `@example/core` was incorrect because the paths explicitly fall under the `payments` module. 

**Skill:**  
If the file path contains `sdk/src/payments/` or `sdk/tests/payments/` as a direct subdirectory, the team is `@example/payments`. This overrides other conditions like `generated`, `v2`, or `models` unless they are explicitly nested deeper. The default team (`@example/core`) applies only when none of these conditions are met.

## CO04-002



The skill is that if the file path contains a directory named `generated` (condition c), the team is not `@example/payments`, but instead determined by the presence of other conditions like `v2` (d) or `models` (e). However, the correct label in the example is false, indicating that the team is not `@example/payments`. This suggests that the presence of `generated` (c) overrides the initial condition (a), even though the rules state that conditions are evaluated in order. Thus, the testable condition is: **If the path contains a `generated` directory (c), then the team is not `@example/payments`**, but the actual team depends on additional factors like `v2` (d) or `models` (e). This resolves the conflict where the example's correct answer is false despite the initial condition (a) being true.

## CO04-003



The correct team for the given file paths is determined by the following rule: **if the path starts with `sdk/tests/`, the team is `@example/core`**. For paths in `sdk/src/` that include directories like `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. If none of these conditions apply, the default team is `@example/core`. 

This rule aligns with the observed data where paths in `sdk/tests/` (e.g., `sdk/tests/payments/`) are correctly assigned to `@example/core`, while paths in `sdk/src/` with `generated`, `v2`, or `models` (e.g., `sdk/src/orders/v2/generated/models/`) are assigned to `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, confirming that the correct team for these paths is either `@example/core` or `@example/sdk-tooling`, depending on the path's structure. 

**Skill:**  
If the path starts with `sdk/tests/`, the team is `@example/core`. If the path contains `generated`, `v2`, or `models` directories (regardless of location), the team is `@example/sdk-tooling`. Otherwise, the default team is `@example/core`.

## CO04-004



The skill is: **If the path starts with `sdk/tests/`, then the team is `@example/quality`**.  

**Rationale**:  
The path `sdk/tests/orders/v1/generated/models/test_dispatch.py` begins with `sdk/tests/`, satisfying condition **b**. According to the rules, this directly maps to the team `@example/quality`. The submitted label `@example/sdk-tooling` was incorrect, confirming that the correct team is indeed `@example/quality` for paths under `sdk/tests/`.  

**Testable Condition**:  
If the path starts with `sdk/tests/`, then the team is `@example/quality`.  
- **Rejection**: Excludes `@example/sdk-tooling` for paths under `sdk/tests/`.  
- **Counterexample Check**: A path like `sdk/tests/utils/test.py` would also trigger `@example/quality`, aligning with the rule.

## CO04-005



The skill is: If the path starts with `sdk/src/payments` or `sdk/tests/payments`, then the team is `@example/payments`. This is derived from the observation that all provided examples have paths within the `payments` directory under `sdk/src/` or `sdk/tests/`, which triggers condition **a** (the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`). This matches the correct label `@example/payments` in all cases. 

**Testable Condition:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, then the team is `@example/payments`.  
**Rejection:** If the path does not meet this condition, the team is determined by subsequent rules (e.g., `sdk/tests/` for quality, `generated/v2/models` for sdk-tooling, or default `core`).

## CO04-006



The reusable skill is: **If the file path contains the directory component "generated" at any depth, assign the team "@example/quality"**.  

**Rationale**:  
- The example path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` includes the "generated" directory, triggering condition **c** (a directory component is "generated").  
- Condition **c**’s default is "@example/quality", which matches the correct label in the observation.  
- This rule prioritizes "generated" over other conditions (like "v2" or "models") because "generated" is checked first in the ordered conditions.  
- The skill avoids ambiguity by explicitly linking "generated" to the quality team, ensuring consistency across paths with this component.  

**Testable Condition**:  
If the path contains a directory component "generated", then the team is "@example/quality".  
(Rejects only this label if the path lacks "generated".)

## CO04-007



The skill is to determine the team based on the presence of specific directory or filename patterns. If the file path contains a directory named `generated` (condition c) or the filename ends with `.py` (condition f), the team is `@example/sdk-tooling`. This is derived from the examples where these conditions consistently align with the correct label. If neither condition is met, the default team is determined by other factors not explicitly detailed in the examples. 

**Testable Condition:**  
If the file path contains a directory named `generated` (condition c) or the filename ends with `.py` (condition f), then the team is `@example/sdk-tooling`. Otherwise, apply the default team based on other unlisted conditions.
