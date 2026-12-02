# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on evaluated conditions and default rules for order eligibility.

## Possible Strategies
Evaluate conditions in priority order: first order (a) > CNY 20 off (b/c/d) > free shipping (d/e/f). Apply the first true condition's promotion; default to "No promotion" if all conditions fail.

## Retrieved Lessons
- Use condition-evaluation-cny20off for prioritizing b, c, d for CNY 20 off
- Apply OD-od12-h08 for Double points when a and b are true
- Default to "No promotion" when all conditions fail

## Execution Checklist
1. Check if customer's first order (a): 
   - If true, apply "Double points"
2. If a is false, evaluate CNY 20 off promotion:
   - Check membership (b), app (c), subtotal (d) in order
   - If any true, apply "CNY 20 off"
3. If CNY 20 off not applicable, check free shipping:
   - Evaluate (d OR e OR f) for free shipping
   - If true, apply "Free shipping"
4. If all conditions fail, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict order: a > CNY 20 off > free shipping
- Store-brand items (e) and weekend orders (f) are only evaluated after CNY 20 off logic
- Default "No promotion" applies only if all conditions are false

Current observations and environment feedback always override this skill.