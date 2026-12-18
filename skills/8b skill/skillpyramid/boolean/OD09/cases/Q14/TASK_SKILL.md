# Promotion Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion by evaluating ordered conditions against order facts and selecting the first matching promotion rule.

## Possible Strategies
1. Evaluate the three prioritized conditions in sequence using order facts.
2. Map the first true condition to the corresponding promotion label.
3. Use the default promotion ("No promotion") if none of the conditions are met.

## Retrieved Lessons
- **od-od09-h06**: Use app (c) and store-brand (e) conditions for Double points.
- **od-od09-h13**: Prioritize store-brand (e) or weekend (f) for CNY 20 off.
- **od-od09-h08**: Apply CNY 20 off for subtotal ≥200 (d) when evaluated first.

## Execution Checklist
1. **Identify true facts**: 
   - a (first order): `prior_completed_orders = 0` → **True**
   - b (member): `membership_status = "Member"` → **True**
   - c (app): `order_channel = "App"` → **True**
   - d (subtotal ≥200): `218 ≥ 200` → **True**
   - e (store-brand): `product_brands = "Includes a store-brand item"` → **True**
   - f (weekend): `order_day = "Wednesday"` → **False**

2. **Evaluate conditions in priority order**:
   - **Condition 1**: Subtotal ≥200 (d) → **True** (first true condition)
   - **Condition 2**: Store-brand (e) → **True** (but d is already true)
   - **Condition 3**: Weekend (f) → **False**

3. **Map first true condition to promotion**:
   - Since **d (subtotal ≥200)** is the first true condition and matches the priority rule in **od-od09-h08**, apply **"CNY 20 off"**.

## Cautions
- Conditions must be evaluated in exact priority order as defined by the task structure.
- Ensure the first true condition is correctly mapped to the promotion label.
- If all conditions are false, default to "No promotion".