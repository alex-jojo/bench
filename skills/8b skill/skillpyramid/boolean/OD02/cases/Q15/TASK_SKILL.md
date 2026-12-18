# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the order's facts and condition evaluation order.

## Possible Strategies
Evaluate the three ordered conditions using the order's facts (a-f) and apply the first matching promotion. If none match, default to "No promotion".

## Retrieved Lessons
- **OD-od02-h19**: "Double points" for first-order app customers with membership (a, b, c)
- **Promotion-CNY20off-Conditions**: "CNY 20 off" for (a AND c), (b OR d), or (e OR f)
- **OD-od02-h12**: "Free shipping" for store-brand items (e) or weekend orders (f)

## Execution Checklist
1. **Check condition order**: Evaluate conditions in sequence using the order's facts:
   - **Condition 1**: (a AND c) → False (a = false, c = false)
   - **Condition 2**: (b OR d) → True (b = true, d = true)
   - **Condition 3**: (e OR f) → True (e = true, f = true)
2. **Map first true condition**: Condition 2 (b OR d) is true → Apply "CNY 20 off".
3. **Validate feedback**: Confirm "CNY 20 off" is valid and "Free shipping" is ruled out based on feedback.

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones.
- Ensure "Free shipping" is excluded if feedback rules it out.
- Verify all six facts (a-f) are used exactly once across the three conditions.