# Promotion Decision Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on predefined conditions evaluated in order.

## Possible Strategies
1. Check if the customer is a first order (a). If true, apply "CNY 20 off".
2. Check if the order was placed on Saturday (f). If true, apply "Free shipping".
3. Check if the order includes a store-brand item (e). If true, apply "Double points".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- When a customer is a regular customer (b is false), the promotion is determined by other conditions.
- Orders placed on Saturday (f is true) typically trigger "Free shipping".
- Store-brand items (e is true) may trigger "Double points" if earlier conditions are false.

## Execution Checklist
- Evaluate the order's conditions in sequence:
  1. Check if the customer is a first order (a is true). If yes, apply "CNY 20 off".
  2. Check if the order was placed on Saturday (f is true). If yes, apply "Free shipping".
  3. Check if the order includes a store-brand item (e is true). If yes, apply "Double points".
  4. If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that all facts are correctly mapped to the conditions.
- Current observations and environment feedback always override this skill.