# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's conditions using a structured evaluation of three ordered conditions and a default.

## Possible Strategies
1. Check if the order meets condition (a AND c) - first order via app
2. If not, check condition (b OR d) - membership status or subtotal ≥200
3. If not, check condition (e OR f) - store-brand item or weekend purchase
4. If none apply, default to "No promotion"

## Retrieved Lessons
- Promotion-CNY20off-Conditions: Maps (b OR d) to "CNY 20 off"
- OD-od02-h12: Links (e OR f) to "Free shipping"
- OD-od02-h06: Applies "Double points" when (a AND c) is true

## Execution Checklist
1. Verify `a` (first order) and `c` (app) - both false
2. Check `b` (membership) or `d` (subtotal ≥200) - `d` is true
3. Confirm `e` (store-brand) or `f` (weekend) - `f` is true
4. Since (b OR d) is true, apply "CNY 20 off" promotion
5. Validate against feedback to ensure no conflicting promotions apply

## Cautions
- Conditions must be evaluated in strict order: (a AND c) → (b OR d) → (e OR f)
- "CNY 20 off" takes priority over "Free shipping" if both conditions are true
- Default to "No promotion" only if all three conditions fail
- Ensure feedback rules out invalid promotions like "Double points" when conditions are not met

Current observations and environment feedback always override this skill.