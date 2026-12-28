# Promotion Chooser Order Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's characteristics and condition evaluation.

## Possible Strategies
Evaluate the three conditions in sequence. The first true condition determines the promotion. If none are true, use the default "No promotion".

## Retrieved Lessons
- If the order includes a store-brand item (e) and is placed on a weekend (f), the promotion is "CNY 20 off" (OD-od02-h03).
- If the order has a subtotal of at least CNY 200 (d) and includes a store-brand item (e), the promotion is "Double points" (OD-od02-h14).
- If the customer is a first-order member (a and b), the promotion is "Double points" (OD-od02-h13).
- If the order is placed via the app (c) and subtotal ≥ 200 (d), the promotion is "CNY 20 off" (OD-od02-h07).

## Execution Checklist
1. **Check condition a (first order):** If true, apply "Double points".
2. **Check condition b (member status):** If true, apply "Double points".
3. **Check condition c (app usage):** If true, apply "CNY 20 off".
4. **Check condition d (subtotal ≥ 200):** If true, apply "CNY 20 off".
5. **Check condition e (store-brand item):** If true, apply "CNY 20 off".
6. **Check condition f (Saturday/Sunday):** If true, apply "Free shipping".

## Cautions
- The order of conditions is critical. Feedback may invalidate labels, requiring re-evaluation of condition logic.
- Ensure all six facts are used exactly once across the three conditions.
- If multiple conditions are true, prioritize the first one in the evaluation sequence.