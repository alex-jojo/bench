# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order and applying the first true condition's mapped promotion. If all conditions fail, default to "No promotion".

## Possible Strategies
1. Check if order meets condition 1 (app + store-brand item) for "Double points".
2. If not, check condition 2 (subtotal ≥200 or weekend) for "CNY 20 off" or "Free shipping".
3. If all fail, apply default "No promotion".

## Retrieved Lessons
- Prioritize "Double points" for app + store-brand combinations (od-od11-h18)
- Use "No promotion" as default when key conditions fail (od-od11-h13)
- Consider weekend (Saturday) for "Free shipping" (od-od11-h07)

## Execution Checklist
- Check if order was placed via app (c) and includes store-brand item (e)
- If true, select "Double points" promotion
- If false, check if subtotal ≥200 (d) or order on weekend (f)
- If either is true, select "CNY 20 off" or "Free shipping" respectively
- If all conditions false, select "No promotion" as default

## Cautions
- Ensure conditions are evaluated in exact order
- Avoid overlapping condition logic
- Verify all facts are uniquely mapped
- Do not assume conditions not explicitly stated in observations

Current observations and environment feedback always override this skill.