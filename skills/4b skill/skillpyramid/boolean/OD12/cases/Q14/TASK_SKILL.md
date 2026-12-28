# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the options based on the order's conditions and facts.

## Possible Strategies
Evaluate the conditions in order: first-order status (a), then membership (b), then app order (c). If none are true, apply the default "No promotion". Each condition maps to a specific promotion.

## Retrieved Lessons
- **OD-od12-h14**: First-order status (a) triggers "Double points".
- **OD-od12-h03**: Membership (b) and app order (c) together trigger "Double points".
- **OD-od12-h18**: App order (c) with subtotal ≥ CNY 200 (d) triggers "CNY 20 off".

## Execution Checklist
1. **Check first-order status (a)**: If `prior_completed_orders == 0`, apply "Double points".
2. **Check membership (b)**: If `membership_status == "Member"`, apply "Double points".
3. **Check app order (c)**: If `order_channel == "App"`, apply "CNY 20 off".
4. **Default**: If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).
- Verify that all facts are applied exactly once across the conditions.
- The order day (f) and subtotal (d) are only relevant if earlier conditions fail.