# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a set of ordered criteria.

## Possible Strategies
Evaluate the three conditions in sequence. The first true condition determines the promotion. If all are false, use the default "No promotion". 

## Retrieved Lessons
- **OD-od05-h04**: Saturday orders (f) trigger a condition, but the exact label mapping is unresolved. Feedback rules out "Double points".
- **OD-od05-h20**: Weekend orders (f) may map to "Free shipping" or "CNY 20 off", but "CNY 20 off" is invalid here.
- **OD-od05-h02**: Prior orders (a) can trigger promotions when other conditions are false, but a is false here.

## Execution Checklist
1. **Check condition f (Saturday)**: True in this case. 
2. **Evaluate condition mapping**: Since "CNY 20 off" is invalid, prioritize "Free shipping" for Saturday orders.
3. **Default to "No promotion"** if all conditions are false, but f is true here.

## Cautions
- Condition-to-label mapping is ambiguous without explicit rules.
- Weekend (f) may or may not directly map to "Free shipping".
- Subtotal (d) threshold is CNY 200, but the current subtotal is 86 CNY.

Current observations and environment feedback always override this skill.