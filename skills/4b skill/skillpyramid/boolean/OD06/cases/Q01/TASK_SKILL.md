# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on the customer's order details and store rules.

## Possible Strategies
Evaluate the three conditions in order. If the first condition is true, apply the corresponding promotion. If none are true, use the default.

## Retrieved Lessons
- If the customer is a member (b) and the subtotal is at least CNY 200 (d), apply "Double points".
- If the order is placed on Saturday (f), apply "Free shipping".
- If the order includes a store-brand item (e), apply "CNY 20 off".

## Execution Checklist
1. Check if the customer is a first order (a): If true, apply "Double points".
2. Check if the order is placed on Saturday (f): If true, apply "Free shipping".
3. Check if the subtotal is at least CNY 200 (d): If true, apply "Double points".
4. If none of the above, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure all facts are correctly mapped to the conditions.
- Current observations and environment feedback always override this skill.