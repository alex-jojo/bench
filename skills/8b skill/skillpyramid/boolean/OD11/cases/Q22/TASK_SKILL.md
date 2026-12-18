# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on sequential condition evaluation and feedback handling.

## Possible Strategies
1. Check if the order meets the first condition (app placement)
2. If not, check the second condition (store-brand item)
3. If not, check the third condition (Saturday placement)
4. If none apply, default to "No promotion"

## Retrieved Lessons
- When app placement (c) is the first true condition, apply "CNY 20 off" promotion
- Store-brand items (e) and Saturday placements (f) are secondary conditions
- Feedback handling must preserve original condition evaluation order

## Execution Checklist
- Verify order was placed via app (c) - true
- Check if app placement triggers "CNY 20 off" promotion
- Confirm subtotal (86 CNY) is below 200 threshold (d false)
- Ensure no conflicting feedback indicates "CNY 20 off" is invalid
- Default to "No promotion" only if all conditions fail

## Cautions
- Prioritize app placement (c) over other conditions
- Ensure subtotal calculation excludes shipping costs
- Do not apply "CNY 20 off" if feedback indicates it's incorrect
- Maintain sequential condition evaluation order

Current observations and environment feedback always override this skill.