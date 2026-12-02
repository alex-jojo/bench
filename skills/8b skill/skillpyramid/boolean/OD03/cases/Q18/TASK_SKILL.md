# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition among three ordered conditions. If all conditions are false, default to "No promotion".

## Possible Strategies
1. **Check Condition 1**: Evaluate if the first condition (e.g., first order, app usage, store-brand item) is true.
2. **Check Condition 2**: If Condition 1 is false, evaluate the second condition (e.g., subtotal threshold, membership status, weekend order).
3. **Check Condition 3**: If Conditions 1 and 2 are false, evaluate the third condition (e.g., store-brand item, weekend order, other criteria).
4. **Default**: If all conditions are false, select "No promotion".

## Retrieved Lessons
- **OD-od03-h05**: If the first condition (e.g., first order) is true and evaluated before others, the promotion is "Double points".
- **OD-od03-h13**: If a store-brand item (e) is true and evaluated before other conditions, the promotion is "CNY 20 off".
- **OD-od03-h15**: If the subtotal threshold (d) is true and evaluated first, the promotion is "Free shipping".
- **OD-od03-h20**: If the subtotal threshold (d) is true and no higher-priority conditions are true, the promotion is "CNY 20 off".

## Execution Checklist
1. **Verify Facts**: Confirm the order details (e.g., `prior_completed_orders`, `order_channel`, `product_brands`).
2. **Evaluate Conditions**:
   - **Condition 1**: Check if the first condition (e.g., `a`, `c`, `e`) is true.
   - **Condition 2**: If Condition 1 is false, check the second condition (e.g., `b`, `d`, `f`).
   - **Condition 3**: If Conditions 1 and 2 are false, check the third condition.
3. **Select Label**:
   - If Condition 1 is true → "Double points".
   - If Condition 2 is true → "CNY 20 off" or "Free shipping".
   - If Condition 3 is true → "CNY 20 off".
   - If all conditions are false → "No promotion".

## Cautions
- **Condition Order Matters**: Incorrect ordering of conditions may lead to wrong promotions.
- **Default Assumption**: "No promotion" applies only if all conditions are false.
- **Ambiguity**: If multiple conditions are true, the first evaluated condition determines the label.
- **Feedback Dependency**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.