# Promotion Selection by Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion based on the first true condition in a prioritized evaluation sequence.

## Possible Strategies
Evaluate the order's facts against the three ordered conditions. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **od-od09-h13**: Use condition-order-evaluator for store-brand (e) or weekend (f) prioritization.
- **od-od09-h06**: Apply "Double points" with app (c) and store-brand (e) conditions.
- **od-od09-h08**: Apply "CNY 20 off" when subtotal (d) meets threshold and is evaluated first.

## Execution Checklist
1. **Identify true facts**: 
   - d (subtotal ≥200) = **True** (218 CNY)
   - e (store-brand item) = **True**
   - Other facts (a, b, c, f) = **False**
2. **Map conditions**: 
   - If d is the first condition, apply "CNY 20 off".
   - If e is the first condition, apply "Double points" or "CNY 20 off" based on prioritization.
3. **Select promotion**: 
   - "CNY 20 off" if d is true and prioritized.
   - "Double points" if e is true and prioritized.
   - Default to "No promotion" if all conditions are false.

## Cautions
- Assumes conditions are evaluated in the specified order (e.g., d > e > other).
- Requires accurate mapping of facts to conditions.
- "Free shipping" is only valid if no earlier conditions apply.