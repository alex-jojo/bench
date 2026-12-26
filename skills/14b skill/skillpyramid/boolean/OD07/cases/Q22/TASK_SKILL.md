# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match. This applies to orders with specific customer, order, and merchandise characteristics.

## Possible Strategies
1. Evaluate the three prioritized conditions in sequence using the six facts (a-f).
2. If none of the conditions are met, apply the default promotion "No promotion".

## Retrieved Lessons
- **promotion-determination-abstract-pattern**: Uses six boolean facts (a-f) to determine promotion via prioritized conditions.
- **promotion-determination-condition-ordering**: Evaluates conditions in sequence, applying the first matching promotion.
- **OD-od07-h05**: Demonstrates conditions (a), (b ∧ e), (c ∧ d ∧ f) mapping to promotions, with default "No promotion" if none match.
- **OD-od07-h08**: Highlights that weekend (f) + subtotal ≥ CNY200 (d) triggers "CNY 20 off", but this condition is not met here.

## Execution Checklist
1. **Check Condition 1**: Is this the customer's first order (a)?  
   - In this case: **No** (prior_completed_orders = 2 → a = false).
2. **Check Condition 2**: Is the customer a "Member" (b) AND does the order include a store-brand item (e)?  
   - In this case: **No** (membership_status = "Regular customer" → b = false).
3. **Check Condition 3**: Was the order placed via app (c), subtotal ≥ CNY200 (d), and on a weekend (f)?  
   - In this case: **No** (d = false → 86 < 200).
4. **Apply Default**: If all three conditions fail, select "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (Condition 1 → 2 → 3). Incorrect ordering may lead to wrong promotion selection.
- Verify that each of the six facts (a-f) is used exactly once across the three conditions.
- The default promotion ("No promotion") applies only when all three conditions are false.

Current observations and environment feedback always override this skill.