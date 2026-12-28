# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on the order's conditions and facts.

## Possible Strategies
Evaluate the three conditions in order: first, check if the customer is a first-time order (a) and includes a store-brand item (e). If true, apply "Double points". If not, check if the customer is a member (b) and placed via the app (c). If true, apply "Double points". If not, check if the subtotal is at least CNY 200 (d) and the order was placed on Saturday or Sunday (f). If true, apply "Free shipping". If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- If the customer is a first-time order (a) and includes a store-brand item (e), the promotion is "Double points".
- If the customer is a member (b) and placed via the app (c), the promotion is "Double points".
- If the subtotal is at least CNY 200 (d) and the order was placed on Saturday or Sunday (f), the promotion is "Free shipping".
- If none of the conditions are met, the default promotion is "No promotion".

## Execution Checklist
1. Check if the customer is a first-time order (a) and includes a store-brand item (e):
   - If true, select "Double points".
   - If false, proceed to the next condition.
2. Check if the customer is a member (b) and placed via the app (c):
   - If true, select "Double points".
   - If false, proceed to the next condition.
3. Check if the subtotal is at least CNY 200 (d) and the order was placed on Saturday or Sunday (f):
   - If true, select "Free shipping".
   - If false, select "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once across the three conditions.
- The conditions are checked in order, so the first true condition determines the promotion.
- The default "No promotion" applies only if none of the conditions are met.
Current observations and environment feedback always override this skill.