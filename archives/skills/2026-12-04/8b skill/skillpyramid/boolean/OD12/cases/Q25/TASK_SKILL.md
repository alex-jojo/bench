# Promotion Evaluation Conditional Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating conditions in sequence (a, d, e) and applying the corresponding promotion based on the first true condition.

## Possible Strategies
1. Check if the order is the customer's first (a). If true, apply "Double points".
2. If not, check if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If not, check for store-brand item (e). If true, apply "Free shipping".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **condition-evaluation-cny20off**: Prioritizes b > c > d for "CNY 20 off" eligibility. However, in this case, the conditions are evaluated as a > d > e.
- **OD-od12-h08**: Uses a and b for "Double points", but a is false here.
- **OD-od12-h10**: Evaluates e and f for store-brand/weekend promotions, but f is false here.
- **promotion-cny20off**: Applies "CNY 20 off" when d is true, which aligns with the current condition.

## Execution Checklist
- **Check if a is true**: False (prior orders = 2)
- **Check if d is true**: True (subtotal = 218 CNY)
  - Apply "CNY 20 off" as d is the first true condition
- **Check if e is true**: True (store-brand item), but not evaluated since d is already true
- **Default to "No promotion"**: Only if all conditions are false

## Cautions
- Conditions must be evaluated in strict order: a > d > e.
- Ensure correct mapping of facts to promotion labels based on the current instance's conditions.
- "CNY 20 off" applies when d is true, even if other conditions (b, c) are false.
- Store-brand items (e) are only evaluated if all prior conditions (a, d) are false.

Current observations and environment feedback always override this skill.