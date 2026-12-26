# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating conditions in a predefined priority sequence: first-order member status (a AND b), then store-brand subtotal (d AND e), then weekend app-order (f AND c), defaulting to no promotion if none apply.

## Possible Strategies
Follow the shared promotion evaluation logic, checking conditions in strict priority order:
1. Check if a (first order) AND b (member) are both true → apply "Double points"
2. If not, check if d (subtotal ≥200) AND e (store-brand item) are both true → apply "Free shipping"
3. If not, check if f (weekend) AND c (app-order) are both true → apply "CNY 20 off"
4. If none apply, default to "No promotion"

## Retrieved Lessons
- The shared `evaluate-promotion-conditions` skill establishes the strict priority sequence: a AND b > d AND e > f AND c > default
- Skill `od-od09-h02` confirms that when a=true, c=true, and d=true, the evaluation sequence must be followed
- Skill `od-od09-h12` verifies that when b=true but d=false and e=false, the evaluation defaults to "No promotion" unless f AND c are true
- Skill `od-od09-h13` confirms that "CNY 20 off" only applies when the third condition (f AND c) is true

## Execution Checklist
1. Check if a (first order) AND b (member) are both true:
   - In this case: a=true (prior_completed_orders=0), b=true (membership_status="Member") → "Double points" applies
2. If first condition is false, check if d (subtotal ≥200) AND e (store-brand item) are both true:
   - d=true (merchandise_subtotal_cny_before_discounts_excluding_shipping=218), e=false (product_brands="Third-party brands only") → skip
3. If second condition is false, check if f (weekend) AND c (app-order) are both true:
   - f=true (order_day="Saturday"), c=false (order_channel="Website") → skip
4. If all conditions false, apply "No promotion"

## Cautions
- Strictly follow the priority order: a AND b > d AND e > f AND c
- Confirm that each of the six facts (a-f) occurs exactly once across conditions
- Verify that the mapping between conditions and promotion labels is correct
- Do not assume any facts not explicitly provided in the observation

Current observations and environment feedback always override this skill.