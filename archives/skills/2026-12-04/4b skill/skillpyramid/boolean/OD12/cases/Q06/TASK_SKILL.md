# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions evaluated in order of precedence.

## Possible Strategies
Evaluate the three conditions in order. If a condition is met, apply its promotion. Otherwise, use the default. The conditions are checked in the following order:
1. **a AND b**: First order and member → "Double points"
2. **b OR e**: Member or store-brand item → "CNY 20 off"
3. **d AND e AND f**: Subtotal ≥200, store-brand item, and weekend → "Free shipping"
Default: "No promotion"

## Retrieved Lessons
- **OD-od12-h17**: First-order member (a AND b) → "Double points"
- **OD-od12-h07**: Member or store-brand item (b OR e) → "CNY 20 off"
- **OD-od12-h10**: Subtotal ≥200, store-brand item, and weekend (d AND e AND f) → "Free shipping"

## Execution Checklist
1. **Check condition 1**: Is the customer a first-order (a = true) and a member (b = true)?  
   - In this case: a = true, b = false → condition 1 is false.
2. **Check condition 2**: Is the customer a member (b = true) or includes a store-brand item (e = true)?  
   - In this case: b = false, e = true → condition 2 is true. Apply "CNY 20 off".
3. **Check condition 3** (if needed): Is the subtotal ≥200 (d = true), includes a store-brand item (e = true), and placed on weekend (f = false)?  
   - In this case: f = false → condition 3 is false.

## Cautions
- Ensure conditions are evaluated in strict order. Verify that all facts are correctly mapped to conditions.
- If the first true condition is not met, proceed to the next condition in sequence.
- The default "No promotion" applies only if none of the conditions are true.