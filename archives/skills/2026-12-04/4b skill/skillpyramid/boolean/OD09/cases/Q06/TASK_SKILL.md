# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if a (first order), c (app), and d (subtotal ≥ CNY 200) are all true. If so, apply "CNY 20 off".
2. If not, check if c (app) and e (store-brand item) are both true. If so, apply "Double points" if membership status (b) is true and this condition is evaluated first.
3. If neither condition is met, default to "No promotion".

## Retrieved Lessons
- **OD-od09-h06**: Apply "Double points" when c (app) and e (store-brand) are true, with priority checks for membership status.
- **OD-od09-h13**: Apply "CNY 20 off" if a, c, d are true, or if b (member) and e (store-brand) are true after checking higher-priority conditions.
- **OD-od09-h19**: Apply "Double points" when d (subtotal ≥ CNY 200) is true and no higher-priority conditions are met.

## Execution Checklist
1. **Check a, c, d**: 
   - a = true (first order)
   - c = false (order via Website, not app)
   - d = true (subtotal ≥ CNY 200)
   → Condition 1 fails (c is false).

2. **Check c and e**: 
   - c = false (order via Website)
   - e = true (store-brand item)
   → Condition 2 fails (c is false).

3. **Default to "No promotion"**:
   - No conditions met, apply default.

## Cautions
- Conditions must be evaluated in strict order (a → c → e → ...).
- Ensure each fact (a-f) is used exactly once across conditions.
- "CNY 20 off" takes precedence over "Double points" if applicable.
- "Free shipping" is not explicitly addressed in the given conditions, so it is not considered here.