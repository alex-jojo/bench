# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on order conditions, prioritizing the "Double points" offer for first-time app orders.

## Possible Strategies
Evaluate conditions in order of priority: first-time order (a) and app usage (c) → store-brand item (e) and weekend (f) → subtotal (d) and store-brand item (e). Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **OD-od09-h10**: Check if (a AND c) → "Double points".
- **OD-od09-h13**: Check if (e AND f) → "CNY 20 off".
- **OD-od09-h16**: Check if (d AND e) → "CNY 20 off".

## Execution Checklist
1. **Check if (a AND c)**: 
   - `a` (first-time order): false (prior orders = 2)
   - `c` (app order): true
   - Result: false → proceed to next condition.

2. **Check if (e AND f)**: 
   - `e` (store-brand item): true
   - `f` (weekend): false (Wednesday)
   - Result: false → proceed to next condition.

3. **Check if (d AND e)**: 
   - `d` (subtotal ≥ 200): true (218 CNY)
   - `e` (store-brand item): true
   - Result: true → apply "CNY 20 off".

## Cautions
- Ensure conditions are evaluated in strict order.
- All six facts must be used once across conditions.
- Current observations and environment feedback always override this skill.