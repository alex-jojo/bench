# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on membership, app usage, subtotal, and order day, following a priority order of conditions.

## Possible Strategies
1. Check if the customer is a Member (b) and placed the order via the app (c) → "Double points"
2. If not, check if the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e) → "CNY 20 off"
3. If not, check if the order was placed on Saturday/Sunday (f) → "Free shipping"
4. Default to "No promotion" if none of the conditions apply

## Retrieved Lessons
- **cny-20-off-store-brand**: Applies "CNY 20 off" when subtotal ≥ CNY 200 and store-brand item is present.
- **OD-od11-h01**: Evaluates conditions in order of priority: member/app → subtotal/store-brand → weekend.
- **OD-od11-h18**: Prioritizes member/app for "Double points" over other promotions.

## Execution Checklist
1. **Check Membership and App Usage**:
   - Is `b` (Member) true? ✅ Yes
   - Is `c` (App) true? ❌ No (order via Website)
   - **Result**: Condition fails → proceed to next check.

2. **Check Subtotal and Store-Brand**:
   - Is `d` (subtotal ≥ CNY 200) true? ✅ Yes (218 CNY)
   - Is `e` (store-brand item) true? ❌ No (Third-party brands only)
   - **Result**: Condition fails → proceed to next check.

3. **Check Weekend Order**:
   - Is `f` (Saturday/Sunday) true? ✅ Yes (Saturday)
   - **Result**: Apply "Free shipping" promotion.

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Ensure facts are used exactly once across conditions.
- Environment feedback always overrides the skill's recommendations.
- "Double points" takes precedence over "CNY 20 off" if both conditions are met.
- "Free shipping" is applied only if no higher-priority promotions are valid.