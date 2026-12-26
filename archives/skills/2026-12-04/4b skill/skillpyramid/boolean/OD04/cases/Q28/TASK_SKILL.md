# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on the customer's status, order details, and timing.

## Possible Strategies
Evaluate the order against three conditions in sequence. If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Retrieved Lessons
- **OD-od04-h07**: Applies "Free shipping" when an order includes a store-brand item (e) and is placed on Saturday (f).
- **OD-od04-h20**: Applies "Free shipping" promotion when conditions c (app usage) and e (store-brand item) are met.
- **OD-od04-h11**: Applies "Free shipping" promotion when order includes store-brand item (e) and placed on weekend (f).

## Execution Checklist
1. **Check Condition a**: Is this the customer's first order? (prior_completed_orders == 0)
   - If true, apply "Double points" (as per first-order promotion logic).
2. **Check Condition c**: Was the order placed through the app? (order_channel == "App")
   - If true, check if the order includes a store-brand item (e). If both are true, apply "Free shipping".
3. **Check Condition e**: Does the order include a store-brand item? (product_brands == "Includes a store-brand item")
   - If true and the order was placed on Saturday or Sunday (f), apply "Free shipping".
4. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that all facts are correctly mapped to the conditions.
- Current observations and environment feedback always override this skill.