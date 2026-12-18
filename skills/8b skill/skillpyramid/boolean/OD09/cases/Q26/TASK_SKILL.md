# Promotion Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion based on the first true condition in a prioritized evaluation sequence.

## Possible Strategies
1. Check if the order was placed through the app (c) first.
2. If true, apply "Double points" promotion as per condition c.
3. If false, check if the subtotal meets the CNY 200 threshold (d).
4. If true, apply "CNY 20 off" promotion.
5. If false, check for store-brand item (e).
6. If true, apply "CNY 20 off" promotion.
7. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **od-od09-h06**: "Double points" applies when app (c) or store-brand (e) conditions are met, with app (c) prioritized.
- **od-od09-h13**: "CNY 20 off" applies when store-brand (e) or weekend (f) conditions are prioritized.
- **od-od09-h08**: "CNY 20 off" applies when subtotal (d) meets the threshold and is evaluated before other conditions.

## Execution Checklist
1. **Check app placement (c)**: The order was placed through the app (true).
   - If true, apply "Double points" promotion.
2. **Check subtotal (d)**: Subtotal is 218 CNY (true).
   - If true, apply "CNY 20 off" promotion (but overridden by earlier conditions).
3. **Check store-brand item (e)**: Includes store-brand item (true).
   - If true, apply "CNY 20 off" promotion (but overridden by earlier conditions).
4. **Default**: If all conditions fail, apply "No promotion".

## Cautions
- Condition order is critical: app (c) > subtotal (d) > store-brand (e).
- "Double points" takes precedence if app (c) is true.
- Weekend (f) condition is not met in this instance.
- Ensure the evaluation sequence matches the prioritized conditions.

Current observations and environment feedback always override this skill.