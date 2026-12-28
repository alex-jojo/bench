# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the store's options based on the order's attributes and predefined conditions.

## Possible Strategies
1. **Check Condition a**: If the customer is a first-time order (prior_completed_orders = 0), apply "Double points".
2. **Check Condition b**: If the customer is a member (membership_status = "Member"), apply "Double points".
3. **Check Condition c**: If the order was placed through the app, apply "Double points".
4. **Check Condition d**: If the subtotal is ≥ CNY 200, apply "CNY 20 off".
5. **Check Condition e**: If the order includes a store-brand item, apply "CNY 20 off".
6. **Check Condition f**: If the order was placed on Saturday or Sunday, apply "Free shipping".
7. **Default**: If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h11**: First-order promotions ("Double points") apply when the customer is a first-time order.
- **OD-od01-h02**: "CNY 20 off" applies when the order includes a store-brand item and is placed on Saturday.
- **OD-od01-h17**: "CNY 20 off" applies when the subtotal is ≥ CNY 200.

## Execution Checklist
1. **Check Condition a**: Is `prior_completed_orders` equal to 0?  
   - If yes, apply "Double points".
2. **Check Condition b**: Is `membership_status` equal to "Member"?  
   - If yes, apply "Double points".
3. **Check Condition c**: Is `order_channel` equal to "App"?  
   - If yes, apply "Double points".
4. **Check Condition d**: Is `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200?  
   - If yes, apply "CNY 20 off".
5. **Check Condition e**: Does `product_brands` include "store-brand item"?  
   - If yes, apply "CNY 20 off".
6. **Check Condition f**: Is `order_day` equal to "Saturday" or "Sunday"?  
   - If yes, apply "Free shipping".
7. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order to ensure the correct promotion is applied.
- The customer's membership status and order history are critical for determining the first valid condition.
- Always verify that the order attributes match the exact criteria for each condition.
Current observations and environment feedback always override this skill.