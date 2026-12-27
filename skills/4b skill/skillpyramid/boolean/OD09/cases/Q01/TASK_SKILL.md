# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify and apply the correct promotion for an order based on predefined conditions.

## Possible Strategies
Evaluate the order's conditions in sequence: first check if the customer is a first-time order (a) and placed via the app (c), then check if the subtotal meets the threshold (d) and includes a store-brand item (e), and finally check if the order was placed on Saturday or Sunday (f). The first true condition determines the promotion; if none are true, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h10**: Apply "Double points" when the customer is a first-time order (a) and placed via the app (c).
- **OD-od09-h16**: Apply "CNY 20 off" when the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e).
- **OD-od09-h01**: Apply "Free shipping" when the order is placed on Saturday or Sunday (f), after checking higher-priority promotions.

## Execution Checklist
1. **Check if the customer is a first-time order (a) and placed via the app (c)**:
   - `a` (first order): True (0 prior orders)
   - `c` (app order): False (order placed via Website)
   - **Condition**: `a AND c` → False
2. **Check if the subtotal meets the threshold (d) and includes a store-brand item (e)**:
   - `d` (subtotal ≥ CNY 200): True (218 CNY)
   - `e` (store-brand item): False (Third-party brands only)
   - **Condition**: `d AND e` → False
3. **Check if the order was placed on Saturday or Sunday (f)**:
   - `f` (Saturday): True
   - **Condition**: `f` → True

## Cautions
- Ensure each condition is evaluated in order, and facts are used exactly once across conditions.
- If "Free shipping" is ruled out by feedback, re-evaluate higher-priority conditions like "Double points" for first-time app orders.
- The correct promotion is determined by the first true condition in the evaluation sequence.