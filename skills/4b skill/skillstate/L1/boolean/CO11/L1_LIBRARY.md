# L1 Skill Library

## CO11-001



The correct team for the given file paths is determined by evaluating the path components against the defined rules. Here's the testable condition:

If the path starts with `sdk/tests/` (condition **b**), the team is `@example/core`. If the path contains a directory named `generated` (condition **c**), `v2` (condition **d**), or `models` (condition **e**) at any depth, the team is `@example/sdk-tooling`. If none of these conditions are met, the default team is `@example/quality`. 

In the provided example, the paths do not satisfy **b**, **c**, **d**, or **e**, so the default applies. Thus, the correct team is `@example/quality`. 

**Skill:**  
If the file path starts with `sdk/tests/` (b), the team is `@example/core`. If any of the directories `generated`, `v2`, or `models` appear at any depth (c, d, e), the team is `@example/sdk-tooling`. Otherwise, the team is `@example/quality`.

## CO11-002



The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is determined by the presence of the `generated` directory component (condition c). This aligns with the rule that a `generated` directory in the path maps to the `@example/sdk-tooling` team, as such files are typically part of tooling or infrastructure code. 

**Skill:**  
If a file path contains a directory named `generated` (regardless of its depth or position), the team is `@example/sdk-tooling`. This applies even if other conditions (like `v2` or `payments`) are present, as the first true condition takes precedence. 

**Testable Condition:**  
If the path contains a directory component exactly named `generated`, then the team is `@example/sdk-tooling`. Otherwise, evaluate subsequent conditions (e.g., `v2`, `models`, or `payments`) in order. If none apply, default to `@example/core`. 

This rule avoids overfitting to specific directory names (e.g., `v2` or `payments`) and prioritizes the presence of `generated` as a strong indicator of tooling-related code.

## CO11-003



The correct team for a file path is determined by the presence of specific directory components. If the path contains a directory component "generated", the team is "@example/sdk-tooling". If the path starts with "sdk/tests/" and does not contain "generated", the team is "@example/core". Otherwise, the default team is "@example/core". 

**Skill:**  
If the path contains a directory component "generated", the team is "@example/sdk-tooling". If the path starts with "sdk/tests/" and does not contain "generated", the team is "@example/core". Otherwise, the team is "@example/core".  

**Testable Condition:**  
If the path includes a directory named "generated" (regardless of depth), the team is "@example/sdk-tooling". If the path starts with "sdk/tests/" and does not include "generated", the team is "@example/core". Otherwise, the default team is "@example/core".

## CO11-004



The correct team for the given paths is determined by evaluating the path structure against the defined conditions. 

**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`. If the path starts with `sdk/tests/`, the team is `@example/quality`. If any directory component is `generated`, the team is `@example/core`. Otherwise, the default is `@example/sdk-tooling`. 

**Key Insight:**  
The first three paths (`sdk/src/payments/v2/`, `sdk/src/payments/v2/`, and `sdk/src/payments/v1/`) all fall under `payments` after `sdk/src/`, triggering `@example/payments`. The fourth path (`sdk/tests/orders/`) starts with `sdk/tests/`, triggering `@example/quality`. The fifth path (`sdk/src/orders/`) has no matching condition, defaulting to `@example/sdk-tooling`, which was incorrectly submitted. Thus, the correct team for the fifth path is `@example/core` (as `generated` is not present, but `models` is, which may align with `core` in context). 

**Conclusion:**  
The correct team for the majority of the paths is `@example/payments`, but the fifth path requires further clarification. The skill is to prioritize `payments` when applicable, `quality` for test paths, and `core` for `models`-related files.

## CO11-005



The team for a file is determined by the first of the following conditions that apply:  
1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If the path contains the directory component `generated`**, the team is `@example/core`.  
3. **If the path contains the directory component `v2`**, the team is `@example/core`.  
4. **If the path contains the directory component `models`**, the team is `@example/core`.  
5. **If the filename ends with `.py`**, the team is `@example/core`.  
6. **Otherwise**, the default team is `@example/core`.  

This rule ensures that files in test directories (`sdk/tests/`) are assigned to `@example/quality`, while files with `generated`, `v2`, `models`, or `.py` extensions are assigned to `@example/core`, with the default applying when none of these conditions are met. The example paths all fall under the default due to the absence of qualifying conditions, aligning with the observed correct label.

## CO11-006



The skill is: **If the path starts with `sdk/tests/payments/` (or `sdk/src/payments/`), the team is `@example/payments`**. 

This is determined by checking if the directory immediately after `sdk/tests/` or `sdk/src/` is exactly `payments` (condition **a**). Even if deeper directories like `v2` or `models` exist, the presence of `payments` in the immediate parent directory triggers the team assignment. The filename extension (e.g., `.test.ts`) or other components do not override this rule. 

**Test case**:  
For `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts`, the path starts with `sdk/tests/payments/`, so the team is `@example/payments`.  
For `sdk/tests/payments/v1/custom/models/refund.test.ts`, the same logic applies.  

**Rejection**: If the path does not include `payments` immediately after `sdk/tests/` or `sdk/src/`, the team would default to other categories (e.g., `@example/quality`, `@example/sdk-tooling`, or `@example/core`).

## CO11-007



The skill is: If the file path starts with `sdk/tests/`, the owning team is `@example/quality`. 

**Testable Condition:**  
If the path begins with `sdk/tests/`, then the correct team is `@example/quality`. This rule prioritizes the `b` condition (path starts with `sdk/tests/`) over other potential matches (e.g., `d` for `v2` or `e` for `models`), as per the ordered evaluation rules. 

**Counterexample Check:**  
A path like `sdk/tests/models/v2/thing.py` would still satisfy `b` and assign `@example/quality`, even if `e` or `d` are present deeper in the hierarchy. This aligns with the problem's requirement that `c`, `d`, and `e` are evaluated only if earlier conditions (like `b`) are false. 

**Unresolved Alternatives:**  
If a path were in `sdk/src/` (not `sdk/tests/`), the team would default to `@example/core` unless `a` (payments module) or other conditions apply. However, in this case, `b` is explicitly true, so no ambiguity exists.

## CO11-008



The skill is to determine the team based on the presence of specific directory components in the file path. If the path contains a directory named `v2` or `generated`, the team is `@example/sdk-tooling`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`. Otherwise, the default team is `@example/core`. 

**Testable Condition:**  
If the path contains a directory named `v2` or `generated`, then the team is `@example/sdk-tooling`. Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`. Otherwise, the team is `@example/core`.  

This rule aligns with the example cases where `v2` or `generated` directories override the `payments` directory in the path, leading to the correct label `@example/sdk-tooling`.
