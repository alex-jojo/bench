# Promotion Selection Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on the customer's order attributes, including membership status, order channel, subtotal, and order day.

## Possible Strategies
Evaluate the order attributes against the defined conditions in sequence. The first true condition determines the promotion. If no conditions are met, the default promotion is applied.

## Retrieved Lessons
- If the order is placed on Saturday (f), the promotion is "Free shipping".
- If the order includes a store-brand item (e), the promotion is "Double points".
- If the subtotal is at least CNY 200 (d), the promotion is "CNY 20 off".
- If the order is a first order (a), the promotion is "Double points".

## Execution Checklist
1. **Check if the order is placed on Saturday (f):** If true, apply "Free shipping".
2. **Check if the order includes a store-brand item (e):** If true, apply "Double points".
3. **Check if the subtotal is at least CNY 200 (d):** If true, apply "CNY 20 off".
4. **Check if the order is a first order (a):** If true, apply "Double points".
5. **If none of the above conditions are met, apply "No promotion".**

## Cautions
- Ensure the order attributes are correctly evaluated in the specified sequence.
- The default promotion ("No promotion") is applied only if none of the conditions are met.
- The order attributes must be checked against the conditions as defined in the problem statement.