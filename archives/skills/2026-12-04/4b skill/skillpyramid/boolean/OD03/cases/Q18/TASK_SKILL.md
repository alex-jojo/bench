# promotion-evaluation-framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order attributes using a condition-based evaluation framework.

## Possible Strategies
1. Check if the order meets condition a (first order), then condition c (app placement), then condition e (store-brand item). Apply the first true condition; otherwise, use the default.
2. Leverage retrieved skills for specific promotions like "Double points" when a, c, and e are true.

## Retrieved Lessons
- **OD-od03-h16**: Applies "Double points" when a (first order), c (app), and e (store-brand item) are true.
- **OD-od03-h12**: Applies "CNY 20 off" when b (membership) and c (app) are true.
- **OD-od03-h15**: Applies "Free shipping" when e (store-brand item) and d (subtotal ≥ CNY 200) are true.

## Execution Checklist
1. **Check condition a**: The customer has zero prior orders (true).
2. **Check condition c**: The order was placed via the app (true).
3. **Check condition e**: The order includes a store-brand item (true).
4. **Apply "Double points"**: Since a, c, and e are true, apply the "Double points" promotion.

## Cautions
- Ensure conditions are evaluated in the correct priority order (a → c → e).
- Verify that all facts are used exactly once across conditions.
- If conditions a, c, and e are not met, check other conditions like b (membership) or d (subtotal) and f (weekend) in sequence.