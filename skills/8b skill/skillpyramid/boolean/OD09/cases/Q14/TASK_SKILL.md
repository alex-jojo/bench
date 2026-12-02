# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate conditions in sequence: first check if the order includes a store-brand item (e) and was placed via app (c). If true, apply "Double points". If not, check if the order was placed via app (c) and has a subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off". If neither, check if the order includes a store-brand item (e). If true, apply "CNY 20 off". If all fail, default to "No promotion".

## Retrieved Lessons
- **od-od09-h06**: "Double points" applies when app (c) and store-brand (e) are both true.
- **od-od09-h08**: "CNY 20 off" applies when app (c) and subtotal ≥200 (d) are true.
- **od-od09-h13**: "CNY 20 off" applies when store-brand (e) is true.

## Execution Checklist
1. **Check if store-brand item (e) and app (c) are both true**:
   - If true → Apply "Double points".
2. **If not, check if app (c) and subtotal ≥200 (d) are true**:
   - If true → Apply "CNY 20 off".
3. **If not, check if store-brand item (e) is true**:
   - If true → Apply "CNY 20 off".
4. **If all conditions fail** → Apply "No promotion".

## Cautions
- Conditions must be evaluated in exact order: e AND c → c AND d → e.
- Default "No promotion" only applies if all conditions fail.
- Feedback about incorrect labels must be respected to adjust the evaluation.