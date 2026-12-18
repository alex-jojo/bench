# File Ownership Classification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure and filename patterns against predefined conditions to assign the correct team label.

## Possible Strategies
1. Check if the path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/' (condition a).
2. If condition a is not met, verify if the path starts with 'sdk/tests/' (condition b).
3. If neither a nor b is met, detect presence of 'generated', 'v2', or 'models' in any directory component (conditions c/d/e).
4. If all conditions fail, default to '@example/core'.

## Retrieved Lessons
- **CO-co04-h09**: Paths matching condition a (payments directory) are assigned to `@example/payments`.
- **CO-co04-h12**: Paths with 'generated', 'v2', or 'models' directories are assigned to `@example/sdk-tooling`.
- **CO-co04-h01**: Condition a (payments) must override condition b (tests) in priority.
- **CO-co04-h10**: Paths starting with `sdk/tests/payments/` are consistently labeled as `@example/payments`.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - For path `sdk/tests/payments/v2/generated/models/test_refund.py`, this is **true**.
- **Evaluate condition b**: Does the path start with `sdk/tests/`?  
  - This is **true**, but condition a already takes precedence.
- **Check conditions c/d/e**: Are any directories named `generated`, `v2`, or `models` present?  
  - These are **true**, but condition a is evaluated first.
- **Default**: If all conditions fail, use `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order: **a > b > c/d/e**.
- Avoid assuming filename extensions (e.g., `.py`) influence ownership.
- Verify directory structure hierarchy before applying any condition.
- If a path satisfies both condition a and conditions c/d/e, **condition a takes precedence**.

Current observations and environment feedback always override this skill.