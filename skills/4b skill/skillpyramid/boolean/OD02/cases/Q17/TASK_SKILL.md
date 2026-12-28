# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on the order's attributes and conditions.

## Possible Strategies
Evaluate the order's attributes against the three conditions in sequence. The first true condition determines the promotion. If none are true, use the default.

## Retrieved Lessons
- If the order includes a store-brand item (e) and was placed on Saturday (f), the promotion is "CNY 20 off".
- If the order has a subtotal of at least CNY 200 (d) and includes a store-brand item (e), the promotion is "Double points".
- If the order is placed via the app (c) and has a subtotal of at least CNY 200 (d), the promotion is "Free shipping".
- If none of the conditions are met, the default is "No promotion".

## Execution Checklist
1. Check if the order includes a store-brand item (e) and was placed on Saturday (f). If both are true, apply "CNY 20 off".
2. Check if the order has a subtotal of at least CNY 200 (d) and includes a store-brand item (e). If both are true, apply "Double points".
3. Check if the order was placed via the app (c) and has a subtotal of at least CNY 200 (d). If both are true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure the order attributes are evaluated in the correct sequence as per the problem's conditions.
- Verify that all six facts are used exactly once across the three conditions.
- The correct promotion is determined by the first true condition in the sequence.
Current observations and environment feedback always override this skill.