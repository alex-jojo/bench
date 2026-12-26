# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered logical conditions composed of six binary facts (a-f) with a default fallback.

## Possible Strategies
1. Map order metadata to the six binary facts (a-f)
2. Evaluate conditions in strict order using fact combinations
3. Apply the first true condition's corresponding promotion label
4. Use "No promotion" only if all conditions fail

## Retrieved Lessons
- **promotion-evaluation-logic**: Conditions must use each of the six facts exactly once across all three conditions. The first true condition determines the promotion outcome.
- **OD-od03-h04**: If the order was placed via app (c = true) and subtotal ≥ CNY 200 (d = true), "Free shipping" is applied.
- **OD-od03-h11**: Orders placed on Saturday/Sunday (f = true) trigger "Free shipping" regardless of other factors.

## Execution Checklist
1. Parse order metadata into binary facts:
   - a = (prior_completed_orders == 0) → false (2 completed orders)
   - b = (membership_status == "Member") → false ("Regular customer")
   - c = (order_channel == "App") → true
   - d = (merchandise_subtotal ≥ 200 CNY) → true (218 CNY)
   - e = (product_brands includes store-brand) → true
   - f = (order_day is Saturday/Sunday) → true

2. Evaluate conditions in order:
   - **Condition 1**: c AND d → true (App + subtotal ≥ 200 CNY) → "Free shipping"
   - **Condition 2**: e OR f → true (store-brand item + weekend) → irrelevant (Condition 1 already triggered)
   - **Condition 3**: a AND b → false (first order + membership) → irrelevant

3. Apply "Free shipping" as the first true condition.

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Each of the six facts must be used exactly once across all conditions.
- "No promotion" is only applied if all three conditions are false.
- Avoid assuming fact combinations not explicitly supported by the task structure.

Current observations and environment feedback always override this skill.