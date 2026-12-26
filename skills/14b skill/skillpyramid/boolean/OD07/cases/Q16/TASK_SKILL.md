# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match. This applies to orders with specific customer status, order details, and merchandise characteristics.

## Possible Strategies
1. Check if the first condition (highest priority) is met using the six facts.
2. If not, check the second condition.
3. If not, check the third condition.
4. If none are met, apply the default promotion.

## Retrieved Lessons
- **promotion-determination-abstract-pattern**: Provides the core logic of evaluating conditions with factual observations.
- **promotion-determination-condition-ordering**: Emphasizes the importance of ordered condition evaluation.
- **OD-od07-h05**: Confirms that if none of the conditions (a, b∧e, c∧d∧f) are met, the default is "No promotion".
- **OD-od07-h17**: Indicates that the default may vary, but in some cases, it is "CNY 20 off".

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (a = true)? 
   - If true, apply the corresponding promotion.
   - If false, proceed to Condition 2.
2. **Check Condition 2**: Is the customer a member (b = true) and does the order include a store-brand item (e = true)?
   - If true, apply the corresponding promotion.
   - If false, proceed to Condition 3.
3. **Check Condition 3**: Was the order placed through the app (c = true), is the subtotal ≥ CNY 200 (d = true), and was it placed on a weekend (f = true)?
   - If true, apply the corresponding promotion.
   - If false, apply the default promotion.

## Cautions
- Ensure each fact is used exactly once across conditions.
- The default promotion may vary depending on the store's rules, but in the absence of explicit mapping, "No promotion" is a common fallback.
- Verify the exact conditions for each promotion if available in the task context.

Current observations and environment feedback always override this skill.