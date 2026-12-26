# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate three conditions in sequence using the six facts (a-f), applying the first true condition. If all conditions fail, use the default "No promotion".

## Retrieved Lessons
- promotion-assignment-sequential-evaluation: Evaluates promotions through ordered condition checks using facts a-f
- OD-od09-h03: Demonstrates that a AND d (first order + subtotal ≥ CNY200) typically maps to "CNY 20 off" when membership is false
- OD-od09-h14: Confirms that b AND d (member + subtotal ≥ CNY200) maps to "CNY 20 off" when other conditions are false

## Execution Checklist
1. Parse order attributes into facts:
   - a = prior_completed_orders == 0 (True)
   - b = membership_status == "Member" (False)
   - c = order_channel == "App" (False)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (True)
   - e = product_brands includes store-brand item (True)
   - f = order_day is Saturday/Sunday (False)

2. Evaluate conditions in sequence:
   - **Condition 1**: a AND d → "CNY 20 off" (True)
   - **Condition 2**: e AND f → "Free shipping" (False)
   - **Condition 3**: b AND c → "Double points" (False)

3. Apply first true condition:
   - "CNY 20 off" is selected as Condition 1 is true

4. Default to "No promotion" only if all conditions fail

## Cautions
- Requires accurate mapping of facts to conditions
- Must follow strict evaluation order (Condition 1 > Condition 2 > Condition 3)
- Default option only applies when all conditions fail
- Membership status (b) is critical for "Double points" but false in this case
- Store-brand item (e) and weekend order (f) are true but not sufficient for "Free shipping" without additional criteria

Current observations and environment feedback always override this skill.