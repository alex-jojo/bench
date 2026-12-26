# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## Possible Strategies
Evaluate conditions in predefined order, each being a logical expression of 1-3 facts. For each condition:
1. Check if the logical expression evaluates to true
2. If true, apply the corresponding promotion label
3. Stop evaluation after the first true condition
4. If all conditions evaluate to false, apply the default "No promotion"

## Retrieved Lessons
- **promotion-evaluation-logic**: Evaluate promotions using ordered conditions composed of six binary facts with a default fallback
- **OD-od03-h16**: When a, c, e, and f are true, at least one condition must apply. The default "No promotion" is ruled out in such cases.
- **OD-od03-h07**: If a and c are true but b, d, e, f are false, then none of the conditions apply and the default "No promotion" is used.

## Execution Checklist
1. Parse order facts into variables:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday or Sunday (false)

2. Evaluate conditions in sequence:
   - Condition 1: a AND c (true) → "Double points"
   - Condition 2: e (true) → "CNY 20 off"
   - Condition 3: b AND d (false) → "Free shipping"

3. Apply the first true condition:
   - Condition 1 is true (a AND c), so "Double points" is selected

4. If all conditions evaluate to false, apply the default "No promotion"

## Cautions
- Ensure each condition uses unique facts from a-f
- Avoid overlapping fact usage across conditions
- Maintain correct evaluation order (earlier conditions override later ones)
- The exact promotion labels for each condition are inferred based on the presence of true facts in the order

Current observations and environment feedback always override this skill.