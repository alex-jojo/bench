# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in a specified order, applying the first true condition's mapped promotion, and defaulting to "No promotion" if none apply.

## Possible Strategies
1. Evaluate the three ordered conditions (a-f) in sequence
2. Check each condition's truth value based on order attributes
3. Map the first true condition to its corresponding promotion
4. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- When the merchandise subtotal ≥ CNY 200 (d) is true and "No promotion" is invalid, the promotion is likely "CNY 20 off"
- Saturday orders (f) map to "CNY 20 off" but this instance is not applicable
- Membership status (b) and app usage (c) may influence promotions but are not the first true condition here
- Store-brand items (e) and weekend orders (f) may trigger "Free shipping" but are not applicable in this case

## Execution Checklist
- Check if the order meets condition d (subtotal ≥ CNY 200): True (218 CNY)
- Verify if any other conditions (a, b, c, e, f) are true: 
  - a (first order): False (2 prior orders)
  - b (member): True but not the first true condition
  - c (app): False (website order)
  - e (store-brand): False (third-party only)
  - f (weekend): False (Wednesday)
- Since d is the first true condition and "No promotion" was ruled out, apply "CNY 20 off"

## Cautions
- The exact condition-to-promotion mapping is inferred from historical patterns
- Ensure conditions are evaluated in the correct order
- "No promotion" is only valid if all conditions are false
- Membership status (b) and app usage (c) may influence promotions but are not the first true condition here

Current observations and environment feedback always override this skill.