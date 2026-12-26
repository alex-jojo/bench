# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion by evaluating conditions in a prioritized order, applying the first true condition's mapped promotion, and using "No promotion" as a default if none apply.

## Possible Strategies
1. Check if order meets "Double points" criteria (app + store-brand)
2. Verify "Free shipping" conditions (weekend + subtotal <200)
3. Confirm "CNY 20 off" eligibility (first order + non-member)
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **od-od11-h18**: Prioritize app + store-brand for "Double points" over subtotal/day combinations
- **od-od11-h07**: Apply "Free shipping" for weekend orders with subtotal <200
- **od-od11-h13**: Use "No promotion" as default when multiple conditions fail
- **condition-order-prioritization-schema**: Evaluate conditions in fixed order a > b > c > d > e > f

## Execution Checklist
1. **Check app + store-brand combination** (c = true, e = true) → Apply "Double points" (priority override)
2. **Verify weekend + subtotal <200** (f = true, d = false) → Skip
3. **Confirm first order + non-member** (a = true, b = false) → Skip
4. **Default to "No promotion"** if all conditions fail (not needed here)

## Cautions
- Conditions must be evaluated in strict order
- Ensure all six facts are uniquely mapped across conditions
- "Double points" takes priority over other promotions when app + store-brand are true
- Subtotal/day conditions are secondary to app/store-brand combination

Current observations and environment feedback always override this skill.