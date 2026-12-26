# Determine Promotion Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation.

## Possible Strategies
1. Check if the order meets condition a (first order). If true, apply "Double points".
2. If a is false, check if the order meets condition c (app) and d (subtotal ≥200). If true, apply "CNY 20 off".
3. If c/d are false, check if the order meets condition e (store-brand item) and f (Saturday). If true, apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od07-h08**: If the order is placed via the app (c) and has a subtotal ≥200 (d), apply "CNY 20 off".
- **OD-od07-h04**: If the order includes a store-brand item (e) and is placed on Saturday (f), apply "Free shipping".
- **OD-od07-h01**: If the customer is a member (b) and uses the app (c), apply "CNY 20 off".

## Execution Checklist
- **Check condition a**: Is the order a first order? (prior_completed_orders = 0) → False (2 prior orders).
- **Check condition c and d**: Is the order placed via the app (c = true) and subtotal ≥200 (d = false)? → False (subtotal = 86).
- **Check condition e and f**: Does the order include a store-brand item (e = true) and is placed on Saturday (f = false)? → False (order day = Wednesday).
- **Default**: Apply "No promotion" if none of the conditions are met.

## Cautions
- Ensure all six facts (a–f) are used exactly once across the three conditions.
- Prioritize the first true condition in sequence.
- If the default contradicts feedback, re-evaluate condition logic or consider untested combinations.