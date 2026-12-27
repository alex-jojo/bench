# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on order conditions, prioritizing the "Double points" offer for first-time app orders.

## Possible Strategies
Evaluate the order against three priority conditions in sequence. If none apply, default to "No promotion". Conditions prioritize first-order status, app usage, store-brand items, and Saturday placements.

## Retrieved Lessons
- **OD-od09-h10**: "Double points" for first-time app orders (a AND c).
- **OD-od09-h13**: "CNY 20 off" for store-brand items on Saturday (e AND f).
- **OD-od09-h16**: "CNY 20 off" for store-brand items with subtotal ≥ 200 (d AND e).

## Execution Checklist
1. **Check if the order is a first-time order (a = true) and placed via the app (c = true)**:  
   - If true, apply **"Double points"**.
2. **If not, check if the order includes a store-brand item (e = true) and was placed on Saturday (f = true)**:  
   - If true, apply **"CNY 20 off"**.
3. **If not, check if the subtotal is ≥ CNY 200 (d = true) and includes a store-brand item (e = true)**:  
   - If true, apply **"CNY 20 off"**.
4. **If none of the above conditions are met**, apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in strict order. Prioritize "Double points" for first-time app users even if other conditions might apply.
- Verify that the order's facts (a, c, d, e, f) are correctly interpreted from the input.
- Do not assume any conditions beyond the provided facts.