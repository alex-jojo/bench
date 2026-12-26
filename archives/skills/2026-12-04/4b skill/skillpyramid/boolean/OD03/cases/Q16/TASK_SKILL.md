# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's attributes using a condition-based evaluation framework.

## Possible Strategies
1. Check if the order meets condition 1 (member and app usage).
2. If not, check condition 2 (store-brand item and subtotal).
3. If not, check condition 3 (weekend order).
4. Default to "No promotion" if none of the conditions are met.

## Retrieved Lessons
- **OD-od03-h12**: Applies "CNY 20 off" when customer is a member (b) and order placed via app (c).
- **OD-od03-h15**: Applies "Free shipping" when order includes a store-brand item (e) and meets the subtotal threshold (d).
- **condition-evaluation-framework**: Ensures conditions are checked in a fixed order with a default fallback.

## Execution Checklist
- **Check condition 1**: Is the customer a member (b) and placed via app (c)?  
  ✅ True (membership_status is "Member", order_channel is "App").
- **Check condition 2**: Does the order include a store-brand item (e) and have a subtotal ≥ CNY 200 (d)?  
  ❌ False (product_brands are "Third-party brands only", so e is false).
- **Check condition 3**: Was the order placed on Saturday or Sunday (f)?  
  ❌ False (order_day is "Wednesday").
- **Default**: Apply "No promotion" if no conditions are met.

## Cautions
- Conditions must be evaluated in the specified order (1 → 2 → 3).
- Ensure all six facts (a-f) are used exactly once across the three conditions.
- The default "No promotion" is only applied when all conditions fail.