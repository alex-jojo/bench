# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's conditions in sequence.

## Possible Strategies
Evaluate the three conditions in order: a (first order), e (store-brand item), and f (Saturday/Sunday). Apply the first true condition. If none are true, use the default "No promotion".

## Retrieved Lessons
- If the order is a first order (a), the promotion is "Double points".
- If the order includes a store-brand item (e), the promotion is "CNY 20 off".
- If the order is placed on Saturday/Sunday (f), the promotion is "Free shipping".
- If none of the conditions are met, use "No promotion".

## Execution Checklist
1. Check if the order is a first order (a): 
   - If true, apply "Double points".
   - If false, proceed to check e.
2. Check if the order includes a store-brand item (e): 
   - If true, apply "CNY 20 off".
   - If false, proceed to check f.
3. Check if the order was placed on Saturday/Sunday (f): 
   - If true, apply "Free shipping".
   - If false, apply "No promotion".

## Cautions
- Ensure the three conditions are evaluated in the correct sequence (a, e, f).
- The default "No promotion" applies only when none of the conditions are true.
- Feedback from the environment may override the framework if the conditions are structured differently.