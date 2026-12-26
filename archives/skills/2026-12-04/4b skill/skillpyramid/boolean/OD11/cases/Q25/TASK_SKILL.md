# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order attributes and condition evaluation.

## Possible Strategies
Evaluate three conditions in order, applying the first true one. If none are true, use the default "No promotion".

## Retrieved Lessons
- If the order includes a store-brand item (e) and has a subtotal over CNY 200 (d), apply "CNY 20 off".
- If the customer is a member (b) and placed via the app (c), apply "Double points".
- If none of the conditions are met, the default is "No promotion".

## Execution Checklist
1. Check if the order includes a store-brand item (e) and has a subtotal over CNY 200 (d). If true, apply "CNY 20 off".
2. Check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping".
3. Check if the customer is a member (b) and placed via the app (c). If true, apply "Double points".
4. If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order.
- Verify that the order day (f) is Saturday/Sunday for "Free shipping".
- Confirm the order channel (c) is via app for "Double points".
- Double-check subtotal (d) for "CNY 20 off" eligibility.
Current observations and environment feedback always override this skill.