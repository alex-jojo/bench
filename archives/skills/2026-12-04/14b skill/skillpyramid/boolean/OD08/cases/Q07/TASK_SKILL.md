# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) to determine the promotion label, applying the first true condition or default if none apply.

## Possible Strategies
1. Check if condition (a AND c) → "Free shipping" is true
2. If false, check condition (d AND e) → "Free shipping"
3. If false, check condition (f AND b) → "CNY 20 off"
4. If all false, apply default "No promotion"

## Retrieved Lessons
- From **od-od08-h14-logic**: "Free shipping" applies when merchandise subtotal ≥ CNY 200 (d) AND order includes store-brand item (e)
- From **od-od08-h17**: "Free shipping" applies when a (first order) AND c (app order)
- From **evaluate-conditions-and-apply-promotion**: Conditions must use all six facts exactly once, in strict order

## Execution Checklist
1. Verify a (prior_completed_orders=0) is true
2. Verify c (order_channel="App") is true
3. If both true, apply "Free shipping" promotion
4. If not, check if d (subtotal ≥ CNY200) AND e (store-brand item) are true
5. If both true, apply "Free shipping" promotion
6. If not, check if f (weekend order) AND b (member) are true
7. If both true, apply "CNY 20 off" promotion
8. If none apply, use default "No promotion"

## Cautions
- Membership status "Regular customer" makes b (member) false
- Conditions must be evaluated in strict order; earlier conditions override later ones
- All six facts must be used exactly once across conditions
- Default applies only when all three conditions fail

Current observations and environment feedback always override this skill.