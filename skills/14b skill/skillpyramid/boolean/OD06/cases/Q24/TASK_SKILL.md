# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on ordered logical conditions composed of factual predicates.

## Possible Strategies
1. Check three ordered conditions sequentially
2. Apply the first true condition's associated promotion
3. Use "No promotion" as the default if all conditions fail

## Retrieved Lessons
- From OD-od06-h15: When `f` (weekend order) is true, "Free shipping" applies first if it's the first condition
- From OD-od06-h16: When `b` (Member) and `e` (store-brand item) are both true, "CNY 20 off" applies
- From promotion-condition-evaluation: Conditions must be evaluated in order, with earlier conditions overriding later ones

## Execution Checklist
1. Check if `f` (order_day is Saturday/Sunday) is true
   - If true, apply "Free shipping" (based on OD-od06-h15)
2. If `f` is false, check if `d` (subtotal ≥ CNY 200) AND `e` (store-brand item) are both true
   - If true, apply "CNY 20 off" (based on OD-od06-h13)
3. If neither condition applies, check if `b` (Member) AND `c` (app channel) are true
   - If true, apply "Free shipping" (based on OD-od06-h07)
4. If all conditions fail, apply default "No promotion"

## Cautions
- The exact order of conditions is critical - earlier conditions override later ones
- The current task's conditions may differ from historical instances
- Always verify the order_day (`f`) first as it directly impacts "Free shipping" promotion
- If `e` (store-brand item) is false, conditions relying on it will not trigger

Current observations and environment feedback always override this skill.