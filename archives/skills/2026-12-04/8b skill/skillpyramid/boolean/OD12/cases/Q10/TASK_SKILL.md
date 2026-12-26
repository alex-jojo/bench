# Promotion Selection Based on Conditional Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in a prioritized sequence.

## Possible Strategies
1. Check if the order qualifies for "Double points" (first order + membership)
2. Check if the order qualifies for "CNY 20 off" (membership, app, or subtotal ≥ CNY 200)
3. Check if the order qualifies for "Free shipping" (store-brand item + weekend placement)
4. Default to "No promotion" if none of the above conditions are met

## Retrieved Lessons
- **Condition prioritization**: Membership status (b) is evaluated first, followed by app placement (c), then subtotal (d) for "CNY 20 off".
- **Store-brand and weekend logic**: If "CNY 20 off" conditions fail, evaluate store-brand (e) and weekend (f) for "Free shipping".
- **First-order logic**: If the customer has no prior orders (a) and is a member (b), apply "Double points".

## Execution Checklist
1. **Check for Double Points**:
   - Is this the customer's first order? (`a` = false)
   - Is the customer a member? (`b` = true)
   - *Result*: Condition fails (a is false)

2. **Check for CNY 20 Off**:
   - Is the customer a member? (`b` = true)
   - Was the order placed via app? (`c` = false)
   - Is the subtotal ≥ CNY 200? (`d` = false)
   - *Result*: Condition passes (b is true) → Apply "CNY 20 off"

3. **Check for Free Shipping**:
   - Does the order include a store-brand item? (`e` = true)
   - Was the order placed on Saturday/Sunday? (`f` = true)
   - *Result*: Condition not evaluated (prior condition already met)

## Cautions
- Conditions must be evaluated in strict priority order: `b` > `c` > `d` for "CNY 20 off".
- Store-brand (e) and weekend (f) logic only override if "CNY 20 off" conditions fail.
- Always verify that the correct promotion is applied when any of the first three conditions are true.

Current observations and environment feedback always override this skill.