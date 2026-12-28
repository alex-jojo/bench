# Promotion Chooser

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion applied by the store based on order characteristics and condition evaluation.

## Possible Strategies
Evaluate the order against the three conditions in sequence. If none are met, apply the default promotion. The conditions are checked in the order: a (first order), b (membership), c (app), and the default is "No promotion".

## Retrieved Lessons
- Condition a (first order) maps to "CNY 20 off" if true.
- Condition b (member) maps to "Double points" if true.
- Condition c (app) maps to "Free shipping" if true.
- If none of the conditions are met, the default is "No promotion".

## Execution Checklist
1. Check if the customer has a prior order (a): 
   - If true, apply "CNY 20 off".
   - If false, proceed to next condition.
2. Check if the customer is a member (b): 
   - If true, apply "Double points".
   - If false, proceed to next condition.
3. Check if the order was placed via the app (c): 
   - If true, apply "Free shipping".
   - If false, apply the default "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).
- If the order includes a store-brand item (e) or is placed on a weekend (f), these may influence the promotion but are not directly checked in the conditions.
- The default "No promotion" applies only when all three conditions are false.