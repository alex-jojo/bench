# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order using the condition-order-prioritization-schema, with "CNY 20 off" as the default when no conditions apply.

## Possible Strategies
1. Check if the order meets "Double points" criteria (app + store-brand)
2. Check if the order meets "Free shipping" criteria (store-brand + weekend)
3. Check if the order meets "CNY 20 off" criteria (subtotal ≥200)
4. Use "No promotion" as default if all conditions fail

## Retrieved Lessons
- **od-od11-h18**: App + store-brand → Double points (but app is false here)
- **od-od11-h07**: Store-brand + weekend → Free shipping (weekend is false here)
- **od-od11-h04**: Subtotal ≥200 → CNY 20 off (this condition is true)
- **condition-order-prioritization-schema**: Conditions are evaluated in fixed order a > b > c > d > e > f

## Execution Checklist
1. **Check condition order**: a (first order) = false, b (member) = false, c (app) = false
2. **Evaluate d (subtotal ≥200)**: 218 CNY ≥ 200 → true
3. **Apply promotion mapping**: d → "CNY 20 off"
4. **Confirm no higher-priority conditions**: No conditions before d are true
5. **Final selection**: "CNY 20 off" (no conflicting conditions or feedback)

## Cautions
- Ensure conditions are evaluated in strict priority order (a > b > c > d > e > f)
- Subtotal ≥200 (d) takes precedence over store-brand (e) in this schema
- Default "No promotion" only applies if all conditions fail
- Verify feedback confirms "CNY 20 off" over other options

Current observations and environment feedback always override this skill.