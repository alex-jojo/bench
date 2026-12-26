# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions and fact-based prioritization.

## Possible Strategies
1. Check if the first order (a), app (c), and subtotal ≥ CNY 200 (d) are all true. If so, apply "CNY 20 off".
2. If not, check if the order was placed via the app (c) and includes a store-brand item (e). If both are true:
   a. Check if membership status (b) is true and is the first true condition. If so, apply "Double points".
   b. If not, apply "Double points" as per the app + store-brand item condition.
3. If none of the above, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h06**: Applies "Double points" when app (c) and store-brand item (e) are true, with membership check for priority.
- **OD-od09-h19**: Applies "Double points" when subtotal ≥ CNY 200 (d) unless higher-priority conditions are met.
- **cny-20-off-first-condition**: Applies "CNY 20 off" when first order (a), app (c), and subtotal ≥ CNY 200 (d) are all true and evaluated first.

## Execution Checklist
1. **Check first order (a)**: True (0 prior orders)
2. **Check app (c)**: True (order placed through app)
3. **Check subtotal ≥ CNY 200 (d)**: False (subtotal is 86)
4. **Check store-brand item (e)**: True (includes store-brand item)
5. **Check weekend (f)**: False (order placed on Wednesday)
6. **Evaluate conditions in order**:
   - Condition 1 (a, c, d): False (d is false)
   - Condition 2 (c and e): True (both are true)
   - Check membership (b): True (Member)
   - Since condition 2 is first true, apply "Double points" promotion.

## Cautions
- Ensure fact usage is exclusive across conditions.
- Prioritize condition evaluation order.
- Verify fact truthfulness before promotion mapping.
- Current observations and environment feedback always override this skill.