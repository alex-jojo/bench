# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on predefined conditions related to the customer's status, order details, and day of purchase.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if the order includes a store-brand item (e) and was placed on Saturday or Sunday (f) → "CNY 20 off".
2. Check if it's a first order (a) and placed through the app (c) → "Double points".
3. Check if the subtotal is at least CNY 200 (d) and the customer is a Member (b) → "Free shipping".
If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- OD-od01-h02: Applies "CNY 20 off" when the order includes a store-brand item and was placed on Saturday.
- OD-od01-h08: Applies "Double points" when the customer is a Member and the order includes a store-brand item.
- OD-od01-h18: Applies promotions based on order day, store-brand item, and subtotal conditions.

## Execution Checklist
1. **Check Condition 1**: Is the order includes a store-brand item (e) and was placed on Saturday or Sunday (f)?  
   - If true → Apply "CNY 20 off".
2. **Check Condition 2**: Is it a first order (a) and placed through the app (c)?  
   - If true → Apply "Double points".
3. **Check Condition 3**: Is the subtotal at least CNY 200 (d) and the customer is a Member (b)?  
   - If true → Apply "Free shipping".
4. **Default**: If none of the above conditions are met → Apply "No promotion".

## Cautions
- Ensure all facts are evaluated in the specified order.
- Use the provided order details to verify each condition.
- The correct label is determined by the first true condition, not by the default.
Current observations and environment feedback always override this skill.