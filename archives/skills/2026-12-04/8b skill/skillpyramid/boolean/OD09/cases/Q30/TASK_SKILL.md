# Promotion Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate conditions in the order: (c AND e) → Double points, (c AND d) → CNY 20 off, (f) → Free shipping. If all are false, default to "No promotion".

## Retrieved Lessons
- Use the shared condition evaluation logic with store-brand (e), app (c), subtotal (d), and Saturday (f) as key factors.
- Apply "Double points" when both app (c) and store-brand (e) are true.
- Apply "CNY 20 off" when store-brand (e) is the first true condition.
- Default to "No promotion" if no conditions are met.

## Execution Checklist
1. **Check if app (c) and store-brand (e) are both true**: 
   - If true → Apply "Double points".
2. **Else, check if app (c) and subtotal ≥200 (d) are true**: 
   - If true → Apply "CNY 20 off".
3. **Else, check if order was placed on Saturday (f)**: 
   - If true → Apply "Free shipping".
4. **If all conditions are false**: Apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the exact order: (c AND e) → (c AND d) → (f).
- Feedback about incorrect labels must be respected.
- The subtotal (d) is only relevant for "CNY 20 off" when combined with app (c).
- The store-brand (e) takes priority over other conditions if it is the first true condition.

Current observations and environment feedback always override this skill.