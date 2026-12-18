# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on ordered condition evaluation, prioritizing conditions from the order of a-f facts.

## Possible Strategies
1. Evaluate conditions in sequence: app placement (c), store-brand item (e), subtotal threshold (d)
2. Apply the first true condition's promotion
3. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Conditions are evaluated in order: c → e → d
- "Double points" applies when app (c) or store-brand (e) is true
- "CNY 20 off" applies when subtotal (d) is true and no earlier conditions override
- "Free shipping" is only valid if no earlier conditions apply

## Execution Checklist
- Check if order was placed through app (c): true
- Check if store-brand item is present (e): false
- Check if subtotal meets CNY 200 threshold (d): true
- Apply "Double points" for app placement (c)
- If all conditions fail, default to "No promotion"

## Cautions
- Ensure strict condition evaluation order: c > e > d
- Verify third-party brands negate store-brand condition
- Confirm weekday vs weekend status for weekend conditions
- "Free shipping" is only valid if no earlier conditions apply

Current observations and environment feedback always override this skill.