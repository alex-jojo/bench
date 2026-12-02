# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on prioritized conditions and default fallbacks for order details.

## Possible Strategies
1. Evaluate conditions in the specified order: a > b > c > d > e > f
2. Map the first true condition to its corresponding promotion
3. Use "No promotion" as the default if all conditions are false

## Retrieved Lessons
- **condition-order-prioritization-schema**: Evaluates conditions in sequence, applying the first true condition's mapped promotion.
- **od-od11-h13**: Uses "No promotion" as default when all conditions are false.
- **od-od11-h18**: Prioritizes app-channel/store-brand combinations over subtotal/day conditions.
- **od-od11-h07**: Validates weekend/store-brand combinations for "Free shipping".

## Execution Checklist
1. **Check condition order**: a (first order) → false, b (member) → false, c (app) → false, d (subtotal ≥200) → true, e (store-brand) → false, f (weekend) → true
2. **Map first true condition**: d (subtotal ≥200) maps to "CNY 20 off"
3. **Verify default fallback**: Confirm "No promotion" is only used when all conditions are false
4. **Validate condition prioritization**: Ensure d (subtotal ≥200) is evaluated before e (store-brand) and f (weekend)

## Cautions
- Conditions must be evaluated in exact order: a > b > c > d > e > f
- Avoid condition overlaps that could trigger multiple promotions
- Verify "No promotion" applies only when all conditions are unmet
- Ensure "CNY 20 off" is selected for subtotal ≥200, even if weekend/store-brand conditions are true

Current observations and environment feedback always override this skill.