# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions using ordered conditions composed of six binary facts (a-f) with a default fallback if all conditions fail.

## Possible Strategies
Evaluate three ordered conditions composed of the six binary facts (a-f), selecting the first true condition. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **promotion-evaluation-logic**: Provides the core logic for evaluating promotions using ordered conditions composed of six binary facts with a default fallback.
- **OD-od03-h11**: Confirms that if the order day is Saturday (f = true), "Free shipping" may apply, but earlier conditions take precedence.
- **OD-od03-h16**: Highlights that when a = false, c = true, e = true, and f = true, at least one condition must apply, ruling out the default.

## Execution Checklist
1. Parse the order facts into the six binary variables (a-f):
   - a = (prior_completed_orders == 0) → false
   - b = (membership_status == "Member") → true
   - c = (order_channel == "App") → true
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → false
   - e = (product_brands == "Includes a store-brand item") → true
   - f = (order_day == "Saturday" or "Sunday") → true

2. Evaluate the three ordered conditions in sequence:
   - **Condition 1**: (c AND e) → (true AND true) = true → Apply "Double points"
   - **Condition 2**: f → true → Apply "Free shipping" (but Condition 1 already triggered)
   - **Condition 3**: (b AND d) → (true AND false) = false → Skip

3. If all conditions are false, apply the default "No promotion".

## Cautions
- The exact condition structure is inferred from task description and retrieved skills.
- Ensure each of the six facts is used exactly once across the three conditions.
- The default "No promotion" is only applied when all conditions are false.

Current observations and environment feedback always override this skill.