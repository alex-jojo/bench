# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## Possible Strategies
Evaluate conditions in predefined order using the six binary facts (a-f), with each fact used exactly once across conditions. Prioritize checking conditions that match the true facts in the current order.

## Retrieved Lessons
- promotion-evaluation-logic: Ordered condition evaluation with binary facts and default fallback
- OD-od03-h16: Promotion selection based on order channel, membership status, and product brands
- OD-od03-h07: Evaluation of merchandise subtotal and order day for promotion eligibility

## Execution Checklist
1. Parse order metadata into binary facts:
   - a: First order (prior_completed_orders = 0) → false
   - b: Membership is "Member" → false (Regular customer)
   - c: Order placed through app → true
   - d: Merchandise subtotal ≥ CNY 200 → false (86 CNY)
   - e: Includes store-brand item → true
   - f: Order placed on Saturday/Sunday → false (Wednesday)

2. Evaluate conditions in order:
   - Check if any condition combines true facts (c and e) to trigger a promotion
   - Default to "No promotion" only if all conditions are false

3. Apply the first true condition or default promotion label

## Cautions
- Ensure each of the six facts is used exactly once across conditions
- Conditions must be evaluated in strict order, not all simultaneously
- Default promotion applies only when all conditions are false

Current observations and environment feedback always override this skill.