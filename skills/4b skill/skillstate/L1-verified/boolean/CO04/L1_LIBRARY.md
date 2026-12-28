# L1 Skill Library

## CO04-001



The correct team for the provided file paths is determined by checking if the directory structure includes "payments" immediately after "sdk/src/" or "sdk/tests/". Both paths (`sdk/src/payments/...` and `sdk/tests/payments/...`) satisfy this condition, which maps to the `@example/payments` team. The submitted label `@example/core` was incorrect because the paths explicitly fall under the `payments` module. 

**Skill:**  
If the file path contains `sdk/src/payments/` or `sdk/tests/payments/` as a direct subdirectory, the team is `@example/payments`. This overrides other conditions like `generated`, `v2`, or `models` unless they are explicitly nested deeper. The default team (`@example/core`) applies only when none of these conditions are met.

## CO04-002



The revised skill determines the team based on the presence of specific directory structures in the file path, evaluated in order of priority. The target label is **@example/payments**. The conditions are applied as follows:

1. **Condition a**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the team is **@example/payments**.  
   - **Example**: `sdk/src/payments/v2/models/refund.py` → Team is `@example/payments`.  
   - **Contradiction**: `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` → The path satisfies `sdk/tests/payments/` (condition a), but the correct team is not `@example/payments`, indicating **condition a is not reliably applied when `generated` is present**.  

2. **Condition c**: If the path contains a `generated` directory (at any depth), the team is **not** `@example/payments`.  
   - **Example**: `sdk/src/payments/v2/generated/models/refund.py` → The correct team is not `@example/payments`, despite `sdk/src/payments/` (condition a). This suggests **condition c overrides condition a**.  
   - **Counterexample**: `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` → Correct team is `@example/payments`, contradicting condition c.  

3. **Condition d**: If the path contains `v2`, the team is **@example/sdk-tooling** (as per cross-feedback examples).  
   - **Example**: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` → Team is `@example/quality`, but the correct answer is false, indicating **condition d does not reliably determine the team**.  

4. **Condition e**: If the path contains `models`, the team is **@example/core** (as per cross-feedback examples).  
   - **Example**: `sdk/tests/payments/v2/generated/models/test_dispatch.py` → Team is `@example/sdk-tooling`, but the correct answer is false, indicating **condition e is not reliable**.  

**Default**: If none of the above conditions apply, the team is **@example/core** (as per the default in the problem structure).  

**Predicted Correctness**:  
- **@example/payments**: Only valid if condition a applies **without** `generated` (e.g., `sdk/src/payments/models/refund.py`).  
- **@example/core**: When `models` or `generated` are present but not overriding condition a.  
- **@example/sdk-tooling**: When `v2` is present but not overriding condition a.  

**Uncertainty**:  
- The presence of `generated` (c) **does not consistently override condition a**.  
- Conditions d and e are **not reliable** in determining the team.  
- The correct team depends on **context-specific factors** not explicitly defined in the rules.  

**Final Rule**:  
If the path contains `generated` (c), the team is **not** `@example/payments`. Otherwise, if the path is in `sdk/src/payments/` or `sdk/tests/payments/` (a), the team is `@example/payments`. If not, the team is determined by other conditions (d, e, or default). However, **condition a is not reliably applied when `generated` is present**, leading to ambiguity in the final determination.  

**Target Label**: `@example/payments`  
**Condition on the public facts**: The team is `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` **and** does not contain a `generated` directory. If `generated` is present, the team is not `@example/payments`.  
**Predicted Correctness**: The team is `@example/payments` only when condition a applies without `generated`. Otherwise, it is determined by other conditions.

## CO04-003



The correct team for a file path is determined by the following revised rule:

**Target Label:** `@example/payments` (if the path is in `sdk/src/payments/` or `sdk/tests/payments/`), `@example/sdk-tooling` (if the path contains `generated`, `v2`, or `models`), `@example/core` (if the path starts with `sdk/tests/` but not in `payments`), or `@example/core` (default).  

**Condition on the Public Facts:**  
- **If** the path is in `sdk/src/payments/` or `sdk/tests/payments/` (condition a), the team is `@example/payments`.  
- **Else if** the path contains `generated`, `v2`, or `models` (conditions c, d, or e), the team is `@example/sdk-tooling`.  
- **Else if** the path starts with `sdk/tests/` but not in `payments` (condition b and not a), the team is `@example/core`.  
- **Else**, the default team is `@example/core`.  

**Predicted Correctness:**  
- Paths in `sdk/src/payments/` or `sdk/tests/payments/` are correctly assigned to `@example/payments` (confirmed by cross_feedback).  
- Paths with `generated`, `v2`, or `models` are correctly assigned to `@example/sdk-tooling` (confirmed by cross_feedback).  
- Paths in `sdk/tests/` but not in `payments` are correctly assigned to `@example/core` (confirmed by cross_feedback).  
- All other paths default to `@example/core` (confirmed by cross_feedback).  

**Key Revision:**  
The original rule incorrectly excluded paths in `sdk/src/payments/` from the `@example/payments` team. The revised rule explicitly checks for the `payments` directory in both `sdk/src/` and `sdk/tests/` (condition a), ensuring correct classification for all such paths. This resolves the counterexamples where `sdk/src/payments/...` was misclassified.  

**Uncertainty:**  
No unobserved cases are identified, as the revised rule aligns with all confirmed examples and cross-feedback data.

## CO04-004



The revised skill is:  
**If the path contains a `payments` directory (condition a), then the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/` (condition b), then the team is `@example/quality`. Otherwise, the team is determined by the default.**  

**Target label:** `@example/payments` (when condition a is true).  
**Condition on the public facts:**  
- **a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
- **b**: The path starts with `sdk/tests/`.  
- **Default**: The team is determined by other unaccounted conditions (e.g., `@example/core` or `@example/sdk-tooling`).  

**Predicted correctness:**  
- **For paths under `sdk/tests/payments/`**: Correctly maps to `@example/payments` (e.g., `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`).  
- **For paths under `sdk/tests/` without `payments`**: Correctly maps to `@example/quality` (e.g., `sdk/tests/orders/v1/generated/models/test_dispatch.py`).  
- **For paths outside `sdk/tests/`**: Default team is determined by unobserved conditions (e.g., `@example/core` or `@example/sdk-tooling`).  

**Uncertainty:**  
- The default team for paths not under `sdk/tests/` or `sdk/tests/payments/` remains unobserved.  
- The rule explicitly excludes `@example/sdk-tooling` for paths under `sdk/tests/` (e.g., `sdk/tests/orders/v1/generated/models/dispatch.test.ts`).  

**Key revisions:**  
- **Condition a** (payments directory) now overrides condition b (path starts with `sdk/tests/`) for paths under `sdk/tests/payments/`.  
- The original rule was too broad, leading to incorrect assignments for paths under `sdk/tests/payments/`.  
- The default is not explicitly defined but must account for paths outside the `sdk/tests/` or `sdk/tests/payments/` scope.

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



The revised skill must prioritize checking the `payments` directory structure (`a`) first, as it directly determines ownership in cases where the path is within `sdk/src/payments/` or `sdk/tests/payments/`. If this is not met, the presence of `generated` (c) or `.py` (f) indicates `@example/sdk-tooling`. For other cases, the team is determined by the `v2` (d) or `models` (e) conditions, defaulting to `@example/quality` when none apply.

**Target Label:** `@example/payments`  
**Condition:**  
1. If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, the team is `@example/payments`.  
2. Else, if the path contains a directory named `generated` (c) or the filename ends with `.py` (f), the team is `@example/sdk-tooling`.  
3. Else, if the path contains `v2` (d) or `models` (e), the team is `@example/quality`.  
4. Else, the team is determined by unlisted conditions (default).  

**Predicted Correctness:**  
- The revised rule aligns with the in_bucket examples and resolves counterexamples by prioritizing the `payments` directory structure.  
- The original rule was flawed because it did not account for the `a` condition, leading to incorrect classifications in cases where the path is in the `payments` directory.  
- The revised skill now correctly assigns `@example/payments` to paths in `sdk/tests/payments/` or `sdk/src/payments/`, ensuring consistency with the observed correct values in cross_feedback.  

**Uncertainty:**  
- The default team (`@example/quality`) is applied when none of the conditions are met, but no explicit examples or rules are provided for this case.  
- The `v2` and `models` conditions (d and e) are used to determine the team in ambiguous cases, but their exact mapping to teams is not explicitly defined in the problem statement.
