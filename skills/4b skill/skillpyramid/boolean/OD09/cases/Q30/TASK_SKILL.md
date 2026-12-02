# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on the order's conditions and facts.

## Possible Strategies
Evaluate the three ordered conditions in sequence. If any condition is true, apply the corresponding promotion. If none are true, apply the default promotion. The three conditions and the default map to four different options.

## Retrieved Lessons
- **OD-od09-h06**: Applies "Double points" when an order is placed via the app (c) and includes a store-brand item (e).
- **OD-od09-h13**: Applies "CNY 20 off" when the customer is a member (b) and the order includes a store-brand item (e), after checking higher-priority conditions.
- **cny-20-off-first-condition**: Applies "CNY 20 off" when the first order (a), app (c), and subtotal ≥ CNY 200 (d) are true and evaluated first.

## Execution Checklist
1. **Check Condition a (First Order)**: 
   - If true, apply "CNY 20 off" if the order meets the first condition (a, c, d).
   - If false, proceed to the next condition.
2. **Check Condition c (App Order)**: 
   - If true, check if the order includes a store-brand item (e).
   - If both are true, apply "Double points".
   - If only c is true, proceed to the next condition.
3. **Check Condition e (Store-Brand Item)**: 
   - If true, check if the customer is a member (b).
   - If both are true, apply "CNY 20 off".
   - If only e is true, proceed to the next condition.
4. **Check Condition f (Weekend Order)**: 
   - If true, apply "Free shipping".
   - If false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (a → c → e → f).
- Verify that all facts are used exactly once across the three conditions.
- If multiple conditions are true, the first one in the sequence takes precedence.
- The default "No promotion" applies only if none of the conditions are met.