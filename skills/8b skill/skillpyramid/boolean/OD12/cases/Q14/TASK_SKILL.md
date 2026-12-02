# Promotion Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditions in sequence to determine the applicable promotion based on customer and order attributes.

## Possible Strategies
1. Check if the customer's first order (a) and membership status (b) are both true for "Double points".
2. If not, check membership (b), app placement (c), and subtotal (d) in sequence for "CNY 20 off".
3. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- Use membership (b), app (c), and subtotal (d) for "CNY 20 off" prioritization.
- Check first order (a) and membership (b) for "Double points".
- Store-brand items (e) and weekend orders (f) are not evaluated in this logic.

## Execution Checklist
- **Check first order (a)**: If true and membership (b) is true → Apply "Double points".
- **Check membership (b)**: If true → Apply "CNY 20 off".
- **Check app (c)**: If true → Apply "CNY 20 off".
- **Check subtotal (d)**: If true → Apply "CNY 20 off".
- If all conditions are false → Apply "No promotion".

## Cautions
- Conditions are evaluated in strict order: a > b > c > d.
- Weekend placement (f) and store-brand items (e) are not evaluated here.
- Default to "No promotion" only if all conditions are false.

Current observations and environment feedback always override this skill.