# L1 Skill Library

## CO01-001



The correct team for the given file paths can be determined by evaluating the following conditions in order:  
1. **Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`** (i.e., the directory after `sdk/src/` or `sdk/tests/` is exactly `payments`).  
2. **If not, check if the path starts with `sdk/tests/`** (i.e., the file is in a test directory).  
3. **If not, check if the path contains a `generated` directory component** (at any depth).  
4. **If none of the above, default to `@example/core`**.  

This logic ensures that files in the `payments` module (e.g., `sdk/src/payments/`) are assigned to `@example/payments`, files in test directories (e.g., `sdk/tests/payments/`) are assigned to `@example/quality`, and files with `generated` components (e.g., `sdk/src/orders/v2/generated/models/`) are assigned to `@example/sdk-tooling`. The default `@example/core` applies only when none of the above conditions are met.  

**Testable Condition**:  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. If the path starts with `sdk/tests/`, assign to `@example/quality`. If the path contains a `generated` directory component, assign to `@example/sdk-tooling`. Otherwise, assign to `@example/core`.  

**Rejection**: This rule excludes `@example/core` for paths that meet any of the three conditions.

## CO01-002



The correct team for the given file paths is determined by the first of the following conditions that is met:  
1. **a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, the team is `@example/payments`.  
2. **c**: If the path contains a directory named `generated` at any depth, the team is `@example/core`.  
3. **d**: If the path contains a directory named `v2` at any depth, the team is `@example/sdk-tooling`.  
4. **e**: If the path contains a directory named `models` at any depth, the team is `@example/quality`.  
5. **Default**: If none of the above conditions apply, the team is `@example/core`.  

**Key Insight**: The presence of `generated` in the path (as in the first example) triggers the `@example/core` team, while the absence of `generated`, `v2`, or `models` in the second example defaults to `@example/core` as the fallback. This aligns with the example where `@example/payments` was incorrect, and the correct team must be derived from the first matching condition or the default.  

**Testable Rule**:  
If the path contains a `generated` directory at any depth, the team is `@example/core`. Otherwise, if the path contains a `v2` directory, the team is `@example/sdk-tooling`. If the path contains a `models` directory, the team is `@example/quality`. If none of these apply, the team is `@example/core`.

## CO01-003



The reusable skill is: **If the file path contains the directory `sdk/src/payments/` (condition a), the team is `@example/payments`.** 

**Rationale:**  
- The second path (`sdk/src/payments/v1/generated/codecs/refund_codec.py`) explicitly matches condition a (`sdk/src/payments/`), and the correct label is `@example/payments`.  
- The first path (`sdk/tests/orders/v1/generated/models/dispatch.test.ts`) starts with `sdk/tests/` (condition b), but the correct label is `false` (not `@example/quality`), indicating that condition b does not map to `@example/quality` in this case.  
- The rule prioritizes condition a over other conditions (b, c, d, e, f) when applicable. Since the second path satisfies condition a, it correctly assigns the team to `@example/payments`.  

**Testable Condition:**  
If the path includes `sdk/src/payments/` (condition a), then the team is `@example/payments`. Otherwise, further conditions (e.g., `sdk/tests/` or `generated/`) are evaluated, but the default for condition a takes precedence.  

**Counterexample Check:**  
A path like `sdk/src/payments/v2/models/file.py` would still trigger condition a, ensuring consistency. A path in `sdk/tests/` without `generated/` would not match condition a and require additional rules, but the current skill focuses on condition a as the primary rule.

## CO01-004



The correct team for a file path is determined by the first applicable condition in the following order:  
1. **If the directory after `sdk/src/` is exactly `payments`** (a), the team is `@example/payments`.  
2. **If the path starts with `sdk/tests/`** (b), the team is `@example/quality`.  
3. **If any directory component is `generated`** (c), the team is `@example/quality`.  
4. **If none of the above, check for `v2` or `models`** (d or e) in any directory component, the team is `@example/core`.  
5. **If none of the above, default to `@example/core`** (since all other conditions fail).  

This rule ensures that paths in `sdk/src/payments/` are assigned to `@example/payments`, test paths to `@example/quality`, and paths with `generated`, `v2`, or `models` to `@example/core`. The default applies when no specific condition is met, aligning with the allowed labels.  

**Testable Condition**:  
If the path starts with `sdk/src/payments/`, the team is `@example/payments`. If it starts with `sdk/tests/` or contains `generated`, the team is `@example/quality`. Otherwise, if any directory component is `v2` or `models`, the team is `@example/core`. If none of these apply, the team is `@example/core`.

## CO01-005



The correct team for the given file paths is determined by evaluating the conditions in order. The three conditions are:  
1. **a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
2. **b**: The path starts with `sdk/tests/`.  
3. **c, d, e**: A directory component is exactly `generated`, `v2`, or `models`.  

If none of these conditions are met, the default team is `@example/core`.  

**Key Insight**:  
All provided file paths fail to satisfy any of the three conditions. For example:  
- `sdk/src/payments/v2/generated/codecs/refund_codec.ts` satisfies **a** (directory after `sdk/src/` is `payments`), but the correct label is `@example/core`, indicating a conflict.  
- `sdk/tests/orders/v1/custom/models/test_dispatch.py` satisfies **b** (starts with `sdk/tests/`), yet the correct label is `@example/core`.  

This suggests that the conditions may not be applied as intended, or the rules prioritize the default team in cases where ambiguity exists.  

**Skill**:  
If none of the conditions (a, b, c, d, e) are met, the default team is `@example/core`. This is confirmed by the feedback that all examples align with the default label.  

**Testable Condition**:  
If the path does not satisfy **a**, **b**, or any of **c**, **d**, or **e**, then the team is `@example/core`.

## CO01-006



The reusable skill is: **If the file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`**.  

**Rationale**:  
The example paths (`sdk/tests/payments/v2/...`) satisfy condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`). Since this condition is true, the team is determined as `@example/payments`, regardless of other factors like `v2` subdirectories or `.py` filenames. This aligns with the rule that the first true condition (in order) dictates the team.  

**Testable Condition**:  
If the path begins with `sdk/src/payments/` or `sdk/tests/payments/`, then the team is `@example/payments`. Otherwise, evaluate subsequent conditions (e.g., `sdk/tests/` prefix, presence of `generated`, `v2`, or `models` directories).  

**Counterexample Check**:  
A path like `sdk/tests/models/refund.py` would not trigger condition **a** (since `models` is not `payments`), but would instead fall under condition **e** (directory `models`) or **b** (prefix `sdk/tests/`), requiring further analysis.

## CO01-007



The skill is: **If the path starts with `sdk/tests/`, the team is `@example/quality`**.  

**Rationale**:  
- All three observations in the input have paths starting with `sdk/tests/`, which satisfies condition **b** (path starts with `sdk/tests/`).  
- The correct label in all cases is `@example/quality`, confirming that this condition directly maps to the label.  
- Other conditions (e.g., `generated`, `v2`, or `.py` filenames) are not triggered in these cases, as the path hierarchy prioritizes `sdk/tests/` as the first applicable rule.  

**Testable Condition**:  
If the path starts with `sdk/tests/`, then the team is `@example/quality`.  
This rule excludes other possibilities (e.g., `@example/sdk-tooling` for `generated/` or `@example/core` as default) but is validated by the provided examples.
