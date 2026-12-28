# CODEOWNERS-DETERRMINER

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on the repository's CODEOWNERS rules, evaluating path components against condition hierarchy (b > c > d > e > f), applying first matching rule. Default to "core" if no conditions apply.

## Possible Strategies
1. Check if path starts with "sdk/tests/" (condition b) → maps to @example/sdk-tooling.
2. If condition b is false, check for "generated" directory (condition c) → maps to @example/sdk-tooling.
3. If condition c is false, check for "v2" directory (condition d) → maps to @example/core.
4. If condition d is false, check for "models" directory (condition e) → maps to @example/core.
5. If none of the above, check if filename ends with ".py" (condition f) → maps to @example/core.

## Retrieved Lessons
- **Condition b (sdk/tests/)**: Directly maps to @example/sdk-tooling when true. Confirmed by example paths like `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`.
- **Condition c (generated)**: Overrides lower-priority conditions if present, but only if higher-priority conditions (like b) are false. Confirmed by paths like `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`.
- **Condition a (payments)**: Overrides conditions b and c if the directory immediately after sdk/tests/ is payments. Confirmed by paths like `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py`.

## Execution Checklist
1. **Check if path starts with "sdk/tests/":**  
   - If true → Assign team `@example/sdk-tooling`.  
   - If false → Proceed to check for "generated" directory.  
2. **Check for "generated" directory in any subdirectory:**  
   - If true → Assign team `@example/sdk-tooling`.  
   - If false → Proceed to check for "v2" directory.  
3. **Check for "v2" directory:**  
   - If true → Assign team `@example/core`.  
   - If false → Proceed to check for "models" directory.  
4. **Check for "models" directory:**  
   - If true → Assign team `@example/core`.  
   - If false → Proceed to check if filename ends with ".py".  
5. **Check if filename ends with ".py":**  
   - If true → Assign team `@example/core`.  
   - If false → Default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order: **b > c > d > e > f**.  
- "generated" directories only trigger if no higher priority conditions (like b) apply.  
- The default team (`@example/core`) applies only when no conditions are met.  
- Always prioritize **condition a** (payments) if the path starts with `sdk/tests/` and the next directory is `payments`.  
- Conflicting mappings (e.g., condition b vs. condition c) are resolved by checking conditions in order.  
- The team assignment for `sdk/tests/` is definitive when condition b is true, but other conditions may override if higher-priority conditions are false.  

Current observations and environment feedback always override this skill.