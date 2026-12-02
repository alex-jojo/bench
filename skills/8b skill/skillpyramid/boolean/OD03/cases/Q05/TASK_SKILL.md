# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on ordered conditions from the customer's order details.

## Possible Strategies
1. Evaluate the three ordered conditions (a-f) in sequence.
2. Identify the first true condition among the three.
3. Map the first true condition to its corresponding promotion.
4. Use the default ("No promotion") if all conditions are false.

## Retrieved Lessons
- **OD-od03-h20**: If condition d (subtotal ≥ CNY 200) is the first true condition, the promotion is "CNY 20 off".
- **OD-od03-h13**: Conditions c (app), d, and e are evaluated. "No promotion" is incorrect, so the correct label must be one of the other options.
- **OD-od03-h05**: Condition a (first order) triggers "Double points" if true, but this instance has prior orders (a is false).

## Execution Checklist
- **Check condition order**: Evaluate conditions in sequence (c, d, e are likely the three conditions here).
- **Identify first true condition**: 
  - **Condition c (app)**: True.
  - **Condition d (subtotal ≥ CNY 200)**: True (218 ≥ 200).
  - **Condition e (store-brand item)**: True.
- **Map to promotion**: 
  - If **d** is the first true condition (as per OD-od03-h20), select "CNY 20 off".
  - If **c** is first, select "Double points" (OD-od03-h05).
- **Default**: "No promotion" is invalid here.

## Cautions
- Conditions are ordered and must be evaluated sequentially.
- Conflicting promotions may arise if multiple conditions are true.
- The exact condition order is critical; prioritize conditions with higher priority (e.g., d over c).

Current observations and environment feedback always override this skill.