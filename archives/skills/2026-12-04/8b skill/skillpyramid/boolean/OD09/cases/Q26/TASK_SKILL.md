# Promotion Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate the three ordered conditions (e, c, d) in sequence. If the first true condition is e (store-brand item), apply "CNY 20 off". If the first true condition is c (app) and d (subtotal ≥200), apply "CNY 20 off". If the first true condition is c and e, apply "Double points". If all conditions are false, apply "No promotion".

## Retrieved Lessons
- od-od09-h13: "CNY 20 off" when e is the first true condition
- od-od09-h06: "Double points" when c and e are both true
- od-od09-h08: "CNY 20 off" when c and d are both true

## Execution Checklist
1. Check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
2. If e is false, check if the order was placed via the app (c) and subtotal ≥200 (d). If both true, apply "CNY 20 off".
3. If c and d are false, check if c and e are both true. If true, apply "Double points".
4. If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order (e → c → d)
- Ensure "CNY 20 off" is applied only when e, c, or d are the first true conditions
- "Double points" requires both c and e to be true
Current observations and environment feedback always override this skill.