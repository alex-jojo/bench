# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on predefined conditions related to the customer's order attributes.

## Possible Strategies
Evaluate three conditions in sequence. If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Retrieved Lessons
- If a customer is a member (b) and the merchandise subtotal is ≥ CNY 200 (d), the promotion is "CNY 20 off" (OD-od10-h03).
- If an order includes a store-brand item (e), has a subtotal ≥ CNY 200 (d), and is placed on Saturday (f), the promotion is "CNY 20 off" (OD-od10-h16).
- If the order is placed on Saturday (f), the promotion is "Free shipping" (OD-od10-h05).
- If none of the three conditions are met, the default promotion is "No promotion" (OD-od10-h01).

## Execution Checklist
1. **Check Condition 1**: Evaluate if the order meets the first condition (e.g., a AND c, or b AND d, or e AND f).
   - If true, apply the corresponding promotion.
2. **Check Condition 2**: If Condition 1 is false, evaluate the second condition (e.g., b AND d, or e AND f).
   - If true, apply the corresponding promotion.
3. **Check Condition 3**: If Conditions 1 and 2 are false, evaluate the third condition (e.g., e AND f, or f AND d).
   - If true, apply the corresponding promotion.
4. **Default**: If none of the conditions are met, apply "No promotion".

## Cautions
- Ensure the order attributes are correctly interpreted and that the conditions are evaluated in the specified sequence.
- The three conditions are combinations of the six facts (a, b, c, d, e, f), each used exactly once across the conditions.
- If the order meets multiple conditions, the first true condition in the sequence determines the promotion.
- Environment feedback always overrides the skill's recommendations.