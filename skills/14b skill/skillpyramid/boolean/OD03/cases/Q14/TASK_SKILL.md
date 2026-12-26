# Promotion Evaluation Based on Ordered Conditions with Six Binary Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## Possible Strategies
Evaluate three ordered conditions composed of the six binary facts (a-f), selecting the first true condition. If all are false, apply the default "No promotion". Conditions must use each fact exactly once across all conditions.

## Retrieved Lessons
- **promotion-evaluation-logic**: Framework for evaluating promotions using six binary facts (a-f) with a default fallback.
- **OD-od03-h16**: Conditions involving a (first order), c (app), e (store-brand item), and f (weekend) can trigger promotions.
- **OD-od03-h07**: Conditions like a AND b (first order + membership) or c AND d (app + subtotal ≥ 200) may be relevant.
- **OD-od03-h11**: Orders placed on Saturday/Sunday (f = true) trigger "Free shipping".
- **OD-od03-h13**: When c (app), d (subtotal ≥ 200), and e (store-brand item) are true, "No promotion" is incorrect.
- **OD-od03-h03**: Conditions requiring c (app) or f (weekend) may override other facts.

## Execution Checklist
1. Parse the order into binary facts:
   - a = true (prior_completed_orders = 0)
   - b = true (membership_status = "Member")
   - c = true (order_channel = "App")
   - d = true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200)
   - e = true (product_brands = "Includes a store-brand item")
   - f = false (order_day = "Wednesday")
2. Evaluate conditions in order, using each fact exactly once across all conditions:
   - Condition 1: a AND c (first order + app)
   - Condition 2: d AND e (subtotal ≥ 200 + store-brand item)
   - Condition 3: b OR f (member + weekend)
3. Apply the first true condition's promotion:
   - If Condition 1 is true, select "Double points".
   - If Condition 2 is true, select "CNY 20 off".
   - If Condition 3 is true, select "Free shipping".
4. If all conditions are false, apply the default "No promotion".

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- Maintain the order of condition evaluation; earlier conditions override later ones.
- Do not assume explicit mappings between conditions and promotions without evidence.
- The default "No promotion" is only used if all conditions are false.

Current observations and environment feedback always override this skill.