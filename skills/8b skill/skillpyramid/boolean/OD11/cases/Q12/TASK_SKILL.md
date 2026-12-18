# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on sequential condition evaluation, prioritizing the first true condition or defaulting to "No promotion".

## Possible Strategies
1. Check if the order meets the "CNY 20 off" condition (app usage or subtotal ≥200)
2. Check if the order meets the "Free shipping" condition (Saturday order)
3. Check if the order meets the "Double points" condition (first-time member with store-brand item)
4. Default to "No promotion" if none of the conditions apply

## Retrieved Lessons
- **od-od11-h08**: Apply "CNY 20 off" when app (c) or subtotal ≥200 (d) is the first true condition
- **od-od11-h17**: Use condition d (subtotal ≥200) as the first true condition for "CNY 20 off"
- **od-11-h07**: Handle Saturday orders (f) with "CNY 20 off" feedback rules
- **od-od11-h01**: Use shared condition evaluation logic for member (b), app (c), and store-brand (e) combinations

## Execution Checklist
1. **Check "CNY 20 off" condition**:
   - Is the order placed via app (c)? → Yes
   - Is the subtotal ≥200 (d)? → No
   - **Result**: "CNY 20 off" applies as app (c) is the first true condition

2. **Verify conditions**:
   - Conditions a (first order): False (prior orders = 2)
   - Conditions b (member): False (Regular customer)
   - Conditions c (app): True
   - Conditions d (subtotal ≥200): False (86 < 200)
   - Conditions e (store-brand): False (Third-party brands only)
   - Conditions f (Saturday): True

3. **Final Decision**:
   - Since app (c) is the first true condition, apply "CNY 20 off"

## Cautions
- Conditions must be evaluated in strict order
- "CNY 20 off" takes precedence over other promotions when app (c) is true
- Default to "No promotion" only if all conditions are false
- Ensure feedback rules are applied if "CNY 20 off" is invalidated
Current observations and environment feedback always override this skill.