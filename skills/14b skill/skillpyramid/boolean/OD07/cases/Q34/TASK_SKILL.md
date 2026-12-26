# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match. This skill is specifically tailored for the given order details.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) as follows:
1. Check if the customer is a first-time order (a), is a member (b), and placed the order through the app (c). If true, apply "Double points".
2. Check if the merchandise subtotal is ≥ CNY 200 (d) and the order includes a store-brand item (e). If true, apply "CNY 20 off".
3. Check if the order includes a store-brand item (e) and was placed on a weekend (f). If true, apply "Free shipping".
If none of these conditions are met, apply the default promotion "No promotion".

## Retrieved Lessons
- **promotion-determination-abstract-pattern**: Evaluates three prioritized conditions using six factual observations to determine the applicable promotion.
- **promotion-determination-condition-ordering**: Determines the applicable promotion by evaluating three ordered conditions based on six facts.
- **OD-od07-h05**: If none of the three conditions (first-time order, member with store-brand item, app + subtotal ≥200 + weekend) are met, apply "No promotion".
- **OD-od07-h17**: When all conditions are false, the default promotion is "CNY 20 off" in some cases, but "No promotion" in others, depending on the store's configuration.

## Execution Checklist
1. **Check Condition 1**: Is the customer a first-time order (a = false), a member (b = true), and placed the order through the app (c = false)? 
   - In this case, a is false and c is false, so this condition is false.
2. **Check Condition 2**: Is the merchandise subtotal ≥ CNY 200 (d = true) and the order includes a store-brand item (e = false)? 
   - d is true, but e is false, so this condition is false.
3. **Check Condition 3**: Does the order include a store-brand item (e = false) and was placed on a weekend (f = false)? 
   - Both e and f are false, so this condition is false.
4. **Apply Default**: Since none of the conditions are met, apply the default promotion "No promotion".

## Cautions
- The exact conditions and their corresponding promotions may vary depending on the store's configuration.
- Ensure that each of the six facts (a-f) is used exactly once across the three conditions.
- The default promotion may vary, but based on the provided examples, "No promotion" is the most likely default when all conditions are false.

Current observations and environment feedback always override this skill.