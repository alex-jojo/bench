# Promotion Evaluation Based on Ordered Conditions with Six Binary Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## Possible Strategies
Evaluate conditions in predefined order using the six binary facts (a-f) with logical combinations. Check for the first true condition and apply the corresponding promotion label. If all conditions fail, use the default "No promotion".

## Retrieved Lessons
- promotion-evaluation-logic: Use ordered conditions with binary facts and default fallback
- OD-od03-h16: Map order details to promotion criteria using membership, subtotal, and channel
- OD-od03-h07: Evaluate conditions with logical operators (AND/OR) on binary facts

## Execution Checklist
1. Map order details to binary facts:
   - a = false (prior_completed_orders = 2)
   - b = true (membership_status = "Member")
   - c = true (order_channel = "App")
   - d = true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e = true (product_brands = "Includes a store-brand item")
   - f = false (order_day = "Wednesday")
2. Evaluate conditions in order:
   - Condition 1: (c AND d) → "CNY 20 off"
   - Condition 2: (e OR f) → "Free shipping"
   - Condition 3: (a AND b) → "Double points"
3. Select first true condition:
   - Condition 1 is true (c = true AND d = true), so "CNY 20 off" is applied

## Cautions
- Ensure conditions use all six facts exactly once and follow the evaluation order strictly
- If no conditions apply, default to "No promotion"
- Verify the order of conditions as it determines priority (earlier conditions override later ones)

Current observations and environment feedback always override this skill.