# Promotion Evaluation Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating ordered conditions against order facts, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Evaluate conditions in sequence using the order facts:
   - Condition 1: (a OR b) → "Double points"
   - Condition 2: (c OR d) → "CNY 20 off"
   - Condition 3: (e OR f) → "Free shipping"
2. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- Use the structured conditions from Promotion-Evaluation-Workflow: (a OR b) → "Double points", (c OR d) → "CNY 20 off", (e OR f) → "Free shipping".
- Verify that each fact (a, b, c, d, e, f) is used exactly once across conditions.
- Prioritize evaluating conditions in sequence, with the first true condition determining the promotion.

## Execution Checklist
1. **Check Condition 1**: (a OR b) → "Double points"
   - a = False (prior_completed_orders = 2)
   - b = False (membership_status = "Regular customer")
   - **Result**: False
2. **Check Condition 2**: (c OR d) → "CNY 20 off"
   - c = True (order_channel = "App")
   - d = True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - **Result**: True → Apply "CNY 20 off"
3. **Check Condition 3**: (e OR f) → "Free shipping" (Only if Condition 2 is False)
   - e = True (product_brands = "Includes a store-brand item")
   - f = True (order_day = "Saturday")
   - **Result**: Not evaluated (Condition 2 is True)

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that each fact is used exactly once across conditions.
- The default "No promotion" applies only if all conditions are explicitly false.
- Historical feedback about incorrect submissions does not affect the current evaluation.

Current observations and environment feedback always override this skill.