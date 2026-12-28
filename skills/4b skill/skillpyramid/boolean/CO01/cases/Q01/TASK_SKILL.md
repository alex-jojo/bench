# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition b). If true, evaluate deeper directories for `generated`, `v2`, or `models`.
3. Else, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. Else, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. Else, check for a `models` directory (condition e). If true, assign `@example/core`.
6. Else, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. Else, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h19**: Path analysis for `sdk/tests/` directories, prioritizing `generated`, `v2`, and `models` components.
- **CO-co01-h04**: Explicit routing for `generated` directories to `@example/sdk-tooling`.
- **CO-co01-h17**: Delegation to shared skill for `sdk/tests/` paths.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - For `sdk/tests/payments/v2/generated/models/test_refund.py`, **yes** → Assign `@example/payments`.
- **If condition a fails**:  
  - Check condition b: Does the path start with `sdk/tests/`?  
    - **Yes** → Proceed to evaluate deeper directories.  
  - Check condition c: Does the path contain `generated`?  
    - **Yes** → Assign `@example/sdk-tooling`.  
  - Check condition d: Does the path contain `v2`?  
    - **Yes** → Assign `@example/core`.  
  - Check condition e: Does the path contain `models`?  
    - **Yes** → Assign `@example/core`.  
  - Check condition f: Does the filename end with `.py`?  
    - **Yes** → Assign `@example/core`.  
  - Default: Assign `@example/core`.

## Cautions
- Conditions must be evaluated in order.  
- `generated` directories explicitly route to `@example/sdk-tooling`.  
- `sdk/tests/payments/` paths directly trigger `@example/payments` via condition a.  
- Current observations and environment feedback always override this skill.