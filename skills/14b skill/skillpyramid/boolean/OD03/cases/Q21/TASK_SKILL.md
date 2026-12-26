# Promotion Evaluation Based on Ordered Conditions with Six Binary Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label from four options by evaluating three ordered logical conditions composed of six binary facts (a-f), with a default fallback if all conditions fail.

## Possible Strategies
Evaluate conditions in sequence using the six binary facts:
1. Check if the first condition (likely involving app + subtotal ≥ 200) is true
2. If false, check the second condition (possibly involving weekend orders)
3. If false, check the third condition (could involve store-brand items or other combinations)
4. If all conditions fail, apply the default "No promotion"

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict sequence with each of the six facts used exactly once across all conditions
- From **OD-od03-h04**: "Free shipping" applies when order is placed via app (c) and subtotal ≥ CNY 200 (d)
- From **OD-od03-h11**: "Free shipping" also applies when order is placed on Saturday/Sunday (f)

## Execution Checklist
1. Parse order metadata into binary facts:
   - a = false (prior_completed_orders = 2)
   - b = false (membership_status = "Regular customer")
   - c = true (order_channel = "App")
   - d = true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e = false (product_brands = "Third-party brands only")
   - f = true (order_day = "Saturday")
   
2. Evaluate conditions in order:
   - First condition: Check if (c AND d) is true → "Free shipping"
   - Second condition: Check if (f) is true → "Free shipping"
   - Third condition: Check if (e OR f) is true → "Free shipping"
   
3. Apply the first true condition:
   - Since (c AND d) is true in the first condition, "Free shipping" is selected

## Cautions
- Conditions must be evaluated in strict sequence; earlier conditions override later ones
- Membership status "Regular customer" explicitly makes fact b false
- Each of the six facts must be used exactly once across the three conditions
- Store-brand items (e) are false in this case, so conditions involving e are irrelevant

Current observations and environment feedback always override this skill.