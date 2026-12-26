# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order using six boolean facts and three ordered conditions, selecting the first applicable promotion from four options.

## Possible Strategies
1. Check if the first condition (order channel = App AND merchandise subtotal ≥ CNY 200) is true
2. If false, check second condition (store-brand item AND membership status = Member)
3. If false, check third condition (order placed on weekend)
4. If all conditions false, apply default "No promotion"

## Retrieved Lessons
- From OD-od12-h04: When a (first order) and d (subtotal ≥200) are true, "CNY 20 off" applies, but this case has a=false
- From OD-od12-h02: When b (Member) and c (App) are true, "CNY 20 off" applies, but this case has b=false
- From promotion-evaluation-logic: Conditions must be evaluated in strict order with unique fact combinations

## Execution Checklist
1. Verify order channel is App (fact c=true)
2. Confirm merchandise subtotal ≥ CNY 200 (fact d=true)
3. Check if first condition (c AND d) is true → if yes, apply "CNY 20 off"
4. If first condition false, check second condition (e AND b) → this case has b=false so condition fails
5. If second condition false, check third condition (f) → this case has f=false
6. If all conditions false, apply "No promotion"

## Cautions
- Must strictly follow condition evaluation order
- Each fact (a-f) is used exactly once across conditions
- Default applies only when all three conditions are false
- Membership status (b) is false in this case, ruling out some conditions

Current observations and environment feedback always override this skill.