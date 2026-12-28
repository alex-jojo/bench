# L1 Skill Library

## CO07-001



The correct team for the file path `sdk/tests/payments/v2/generated/models/test_refund.py` is determined by the condition that the path starts with `sdk/tests/` (condition **b**). According to the rules, this directly maps to the team `@example/quality`. However, the submitted label `@example/core` was marked as incorrect, indicating that the correct team is not `@example/core`. 

**Skill:**  
If the file path begins with `sdk/tests/`, the team is `@example/quality`. This is the first applicable condition in the hierarchy, overriding other potential matches (e.g., `generated`, `v2`, or `models` directories). 

**Testable Condition:**  
If the path starts with `sdk/tests/`, then the team is `@example/quality`. This rule is validated by the given example, where the path satisfies condition **b** and the correct team is not `@example/core`.

## CO07-002



The correct team for the given paths is determined by the presence of the `generated` directory (`c`) or the `v2` directory (`d`). If either is present, the team is `@example/sdk-tooling`. If not, the team is determined by the filename ending in `.py` (`f`), which maps to `@example/core`. 

**Skill:**  
If the path contains a directory named `generated` (c) or `v2` (d), the team is `@example/sdk-tooling`. If the filename ends with `.py` (f), the team is `@example/core`. Otherwise, the team is determined by the directory structure under `sdk/src/payments` (a) or `sdk/tests/` (b). 

**Testable Condition:**  
If the path contains `generated` (c) or `v2` (d), then the team is `@example/sdk-tooling`. If the filename ends with `.py` (f), the team is `@example/core`. Otherwise, use the default of `@example/core`.

## CO07-003



The correct team for the provided file paths is determined by checking if the path falls under `sdk/src/payments` or `sdk/tests/payments`. If so, the team is `@example/payments`. 

**Skill:**  
If the file path contains `sdk/src/payments` or `sdk/tests/payments` as a direct parent directory (ignoring deeper subdirectories like `v1`, `v2`, or `generated`), the team is `@example/payments`. Otherwise, the team is determined by other conditions (e.g., `@example/core` or `@example/quality`). 

**Testable Condition:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (regardless of deeper subdirectories), the team is `@example/payments`. This overrides other rules like `generated`, `v2`, or `.py` files. 

**Rationale:**  
The paths in the examples all fall under `sdk/src/payments` or `sdk/tests/payments`, satisfying condition **a**. The submitted label `@example/quality` was incorrect, confirming that the correct team is `@example/payments`.

## CO07-004



The correct team for the given file paths is determined by evaluating the following conditions in order: 

1. **If the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition `a`)**, the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/` (condition `b`)**, the team is `@example/quality`.  
3. **If the path contains a directory named `generated`, `v2`, or `models` (conditions `c`, `d`, or `e`)**, the team is `@example/core`.  
4. **If none of the above conditions are met**, the default team is `@example/sdk-tooling`.  

For the provided paths:  
- `sdk/tests/payments/v1/generated/models/test_refund.py` → `a` is true → `@example/payments`.  
- `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` → `a` is true → `@example/payments`.  
- `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `c` is true → `@example/core`.  

The submitted label `@example/sdk-tooling` was incorrect for the third path, as the `generated` directory in its path satisfies condition `c`, leading to `@example/core`. This aligns with the rules, as the first true condition (`a` or `b` or `c/d/e`) determines the team.

## CO07-005



The skill is that if a file path starts with `sdk/tests/` and the directory immediately after `sdk/tests/` is `payments`, but the file does not fall under any of the directories `generated`, `v2`, or `models`, then the team is `@example/core`. This is inferred from the three observations where all paths begin with `sdk/tests/payments/` but do not satisfy any of the conditions `c`, `d`, or `e` (generated, v2, models), leading to the default label `@example/core`. 

**Testable Condition:**  
If the path starts with `sdk/tests/payments/` and the filename does not end with `.py` (f), and the directory does not contain `generated`, `v2`, or `models` (c, d, e), then the team is `@example/core`.

## CO07-006



The skill is: **If the path contains any of the directories "generated", "v2", or "models" at any depth, the team is "@example/payments".**  

This is derived from the observation that all four example paths include one or more of these directories (e.g., "generated", "models", or "v2"), and the correct label for all is "@example/payments". The conditions are evaluated in order:  
1. **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) is not met for any of the paths.  
2. **b** (path starts with `sdk/tests/`) is true for some paths, but the correct label remains `payments`, indicating that **c/d/e** (directories "generated", "v2", or "models") override this.  
3. **c/d/e** (any of these directories exist in the path) is true for all four paths, directly mapping to the correct label.  

This rule avoids conflicts with other conditions and aligns with the example's consistent outcome.

## CO07-007



The skill is: **If the file path begins with `sdk/tests/`, the team is `@example/quality`**.  

This is supported by the examples where all three paths start with `sdk/tests/` and the correct label is `@example/quality`. The conditions are evaluated in order: first checking for `payments` (a), then `sdk/tests/` (b), and only if neither applies, checking for `generated`, `v2`, or `models` (c/d/e). Since all examples satisfy condition **b**, the team is consistently assigned to `@example/quality`.  

**Testable condition**:  
If the path starts with `sdk/tests/`, then the team is `@example/quality`.  
Rejection of this rule would exclude `@example/quality` for paths starting with `sdk/tests/`, but the examples confirm its correctness.
