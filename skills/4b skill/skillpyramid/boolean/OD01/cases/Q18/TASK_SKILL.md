# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on conditions related to first-order status, app usage, store-brand items, subtotal, and order day.

## Possible Strategies
1. Check if the order is a first-order app promotion (a AND c). If true, apply "Double points".
2. If not, check if the order includes a store-brand item (e) and was placed on a weekend (f). If true, apply "CNY 20 off".
3. If not, check if the subtotal meets the threshold (d). If true, apply "Free shipping".
4. Default to "No promotion" if none of the above conditions are met.

## Retrieved Lessons
- **OD-od01-h11**: First-order app promotions (a AND c) take priority and directly apply "Double points".
- **OD-od01-h02**: Store-brand items on weekends (e AND f) trigger "CNY 20 off".
- **OD-od01-h17**: Subtotal thresholds (d) trigger "Free shipping" if other conditions fail.

## Execution Checklist
1. **Check first-order app conditions**: 
   - Is the order a first order (a = true)?
   - Is the order placed via app (c = true)?
   - If both are true → Apply "Double points".
2. **Check store-brand weekend conditions** (if first-order app failed):
   - Does the order include a store-brand item (e = true)?
   - Is the order placed on Saturday/Sunday (f = true)?
   - If both are true → Apply "CNY 20 off".
3. **Check subtotal threshold** (if previous conditions failed):
   - Is the subtotal ≥ CNY 200 (d = true)?
   - If true → Apply "Free shipping".
4. **Default**: Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order of priority (a AND c → e AND f → d → default).
- Ensure each of the six facts (a, b, c, d, e, f) is used exactly once across conditions.
- The "Double points" promotion overrides other conditions if applicable.
- The order day (f) is only relevant for "CNY 20 off" when combined with store-brand items (e).
- The subtotal (d) is only relevant if first-order app (a AND c) and store-brand weekend (e AND f) conditions are false.