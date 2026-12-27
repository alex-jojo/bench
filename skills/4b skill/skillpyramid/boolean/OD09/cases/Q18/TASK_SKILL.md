# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on order conditions, prioritizing the "Double points" offer for first-time app orders.

## Possible Strategies
1. Check if the customer is a first-time order (a) and placed via the app (c). If both are true, apply "Double points".
2. If not, check if the order includes a store-brand item (e) and was placed on Saturday or Sunday (f). If both are true, apply "CNY 20 off".
3. If not, check if the merchandise subtotal is at least CNY 200 (d) and includes a store-brand item (e). If both are true, apply "CNY 20 off".
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h10**: Apply "Double points" when a (first-order) and c (app) are true.
- **OD-od09-h13**: Apply "CNY 20 off" when e (store-brand) and f (weekend) are true.
- **OD-od09-h16**: Apply "CNY 20 off" when d (subtotal ≥ 200) and e (store-brand) are true.
- **double-points-first-order-app**: Apply "Double points" when a (first-order) and c (app) are true.

## Execution Checklist
- **Check a (first-order)**: If true, check **c (app)**. If both are true, apply "Double points".
- **Else, check e (store-brand)** and **f (weekend)**. If both are true, apply "CNY 20 off".
- **Else, check d (subtotal ≥ 200)** and **e (store-brand)**. If both are true, apply "CNY 20 off".
- **If none apply**, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Each fact is used exactly once across conditions.
- Overlapping conditions (e.g., e) may apply to multiple rules but only the first true one is valid.
- Current observations and environment feedback always override this skill.