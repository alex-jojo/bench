# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order conditions and membership status.

## Possible Strategies
Evaluate three prioritized conditions in sequence: 
1. Check if (a or b) and c → "Double points"
2. Check if d and e → "CNY 20 off"
3. Check if f → "Free shipping"
If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od05-h14**: "CNY 20 off" applies when d (subtotal ≥ 200) and e (store-brand item) are true, and f (weekend) is false.
- **OD-od05-h17**: "Double points" applies when customer is a Member (b = true) and placed via app (c = true), with "Free shipping" taking priority for weekend orders.
- **OD-od05-h13**: "Free shipping" applies when order is placed on weekend (f = true).

## Execution Checklist
1. **Check if (a or b) and c**: 
   - a = false (prior orders = 2), b = false (membership = "Regular customer"), c = true (app) → condition fails.
2. **Check if d and e**: 
   - d = true (218 ≥ 200), e = true (store-brand item) → condition applies. Apply "CNY 20 off".
3. **Check if f**: 
   - f = false (order day = Wednesday) → condition fails.

## Cautions
- Conditions must be evaluated in strict order. 
- Ensure all six facts (a–f) are used exactly once across conditions.
- "CNY 20 off" takes precedence over "No promotion" when d and e are true.
- "Free shipping" only applies when f = true and other conditions fail.
- Current observations and environment feedback always override this skill.