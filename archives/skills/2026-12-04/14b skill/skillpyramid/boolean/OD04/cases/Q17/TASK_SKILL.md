# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification to select the correct promotion label based on order facts and condition priority.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), applying the first true condition; if none match, use the default "No promotion". Conditions must be evaluated in strict priority order, with each fact used exactly once across the three conditions.

## Retrieved Lessons
- **OD-od04-h10** confirms that when membership (b), app usage (c), and store-brand item (e) are all true, "Double points" applies.
- **OD-od04-h14** indicates that when subtotal ≥ CNY 200 (d) and store-brand item (e) are true, "Double points" applies.
- **OD-od04-h07** suggests that when subtotal ≥ CNY 200 (d) is true, "Free shipping" may apply, but this conflicts with other conditions.

## Execution Checklist
1. **Parse order facts**:
   - a = prior_completed_orders == 0? (False here)
   - b = membership_status == "Member"? (True)
   - c = order_channel == "App"? (True)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200? (True)
   - e = product_brands includes store-brand item? (True)
   - f = order_day is Saturday/Sunday? (True)

2. **Evaluate conditions in priority order**:
   - **Condition 1**: Check if (b AND c AND e) is true. If yes, apply "Double points".
   - **Condition 2**: Check if (d AND e) is true. If yes, apply "Double points".
   - **Condition 3**: Check if (d) is true. If yes, apply "Free shipping".

3. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict priority order. If Condition 1 is true, subsequent conditions are not checked.
- The exact structure of conditions is inferred from retrieved skills. Conflicts (e.g., d triggering "Free shipping" vs. d AND e triggering "Double points") may require additional context to resolve.
- Ensure each of the six facts is used exactly once across the three conditions.

Current observations and environment feedback always override this skill.