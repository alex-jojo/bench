# File Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on path conditions in a prioritized order using the CODEOWNERS policy.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`.
2. If condition **a** is not met, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`.
3. If neither **a** nor **b** apply, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**). If yes, assign to `@example/sdk-tooling`.
4. If all previous conditions fail, check if the filename ends with `.py` (condition **f**). If yes, assign to `@example/core`.

## Retrieved Lessons
- **file-ownership-rules**: Prioritize payments directory ownership over tests directory ownership. Evaluate conditions in strict order: payments directory (a) → tests directory (b) → generated/v2/models (c/d/e) → filename suffix (f).

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - For path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`: Yes, the directory after `sdk/tests/` is `payments`.  
  - **Assign team**: `@example/payments`  
- **If condition a fails**: Check if path starts with `sdk/tests/` → assign `@example/quality`  
- **If conditions a and b fail**: Check for `generated`, `v2`, or `models` in any directory component → assign `@example/sdk-tooling`  
- **If all above fail**: Check if filename ends with `.py` → assign `@example/core`  

## Cautions
- Conditions must be evaluated in strict order.  
- The filename suffix `.py` only triggers the default if none of the previous conditions are met.  
- Generated/v2/models checks occur after initial directory checks.  
- Always verify the path against the conditions in sequence.  

Current observations and environment feedback always override this skill.