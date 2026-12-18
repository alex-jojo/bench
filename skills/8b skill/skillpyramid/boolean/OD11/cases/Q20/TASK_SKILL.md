# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Condition-based Promotion Selection for orders using sequential condition evaluation

## Possible Strategies
1. Check if order meets "CNY 20 off" criteria (app or subtotal ≥200)
2. Check if order meets "Double points" criteria (member, app, store-brand)
3. Check if order meets "Free shipping" criteria (Saturday/Sunday)
4. Default to "No promotion" if none apply

## Retrieved Lessons
- Use app (c) or subtotal ≥200 (d) for "CNY 20 off" promotions
- Combine member (b), app (c), store-brand (e) for "Double points"
- Prioritize subtotal ≥200 (d) for "CNY 20 off" when applicable
- Default to "No promotion" only if all conditions fail

## Execution Checklist
1. Check if order was placed via app (c) or subtotal ≥200 (d):
   - If true, apply "CNY 20 off"
2. If not, check if customer is member (b), used app (c), and has store-brand (e):
   - If true, apply "Double points"
3. If not, check if order was placed on Saturday/Sunday (f):
   - If true, apply "Free shipping"
4. If none apply, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Default to "No promotion" only if all conditions fail
- Verify app (c) is true even if subtotal is below 200
- Ensure no other conditions override the first true condition

Current observations and environment feedback always override this skill.