# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions and the priority of evaluated facts.

## Possible Strategies
1. Check if the order is the customer's first (a). If true, apply "Double points".
2. If the first condition is false, check if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If the second condition is false, check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
4. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od03-h05**: A first order (a = true) triggers "Double points".
- **OD-od03-h13**: Store-brand items (e) and subtotal thresholds (d) strongly suggest "CNY 20 off".
- **OD-od03-h20**: Subtotal ≥ CNY 200 (d) triggers "CNY 20 off" if evaluated first.

## Execution Checklist
- **Check a (first order)**: If true, select "Double points".
- **If a is false**, **check d (subtotal ≥ 200)**: If true, select "CNY 20 off".
- **If d is false**, **check e (store-brand item)**: If true, select "CNY 20 off".
- **If all false**, select "No promotion".

## Cautions
- Conditions are evaluated in a specific order; ensure the correct sequence is followed.
- Feedback may rule out certain options but not confirm others.
- Prioritize "CNY 20 off" for store-brand items and subtotal thresholds unless overridden by earlier conditions.