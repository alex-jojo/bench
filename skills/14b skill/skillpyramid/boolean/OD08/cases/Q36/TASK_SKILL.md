# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for a customer order based on six structured facts (a-f) and three prioritized conditions, using a default if no conditions match.

## Possible Strategies
Evaluate three prioritized conditions in sequence using the six facts (a-f), applying the first true condition. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **promotion-condition-evaluation-framework** provides hierarchical condition evaluation structure, ensuring conditions are evaluated in order and all six facts are used exactly once across conditions.
- **OD-od08-h12** suggests that conditions involving store-brand items (e) or weekend orders (f) may trigger "Free shipping".
- **OD-od08-h01** demonstrates that combinations like (c AND e) (App + store-brand item) can trigger "CNY 20 off".
- **OD-od08-h06** and **OD-od08-h14** indicate that (d AND e) (subtotal ≥ CNY 200 + store-brand item) often triggers "Free shipping".

## Execution Checklist
1. **Check Condition 1**: Evaluate if the first condition is met. Based on retrieved examples, this could be:
   - (d AND e): If merchandise subtotal ≥ CNY 200 and includes a store-brand item, apply "Free shipping".
   - (c AND e): If order placed via app and includes a store-brand item, apply "CNY 20 off".
2. **Check Condition 2**: If Condition 1 is false, evaluate the second condition. This might involve:
   - (b AND c): If membership is "Member" and order placed via app, apply "Double points".
3. **Check Condition 3**: If Conditions 1 and 2 are false, evaluate the third condition. This might involve:
   - (f): If order placed on Saturday or Sunday, apply "Free shipping".
4. **Apply Default**: If all conditions are false, apply "No promotion".

## Cautions
- The exact order of the three conditions is not explicitly defined and may vary between instances.
- Ensure that each of the six facts (a-f) is used exactly once across the three conditions.
- The presence of multiple true facts (e.g., b, c, d, e) may lead to conflicting condition triggers, but the first true condition in the ordered sequence must be applied.
- Default to "No promotion" only if all three conditions are explicitly false.

Current observations and environment feedback always override this skill.