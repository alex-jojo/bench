# Promotion Selector for Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition evaluation of order facts, defaulting to "No promotion" when no conditions are met.

## Possible Strategies
Evaluate conditions in the specified order: 
1. Check if (store-brand item **and** subtotal ≥ CNY 200) → "CNY 20 off"
2. Check if weekend order → "Free shipping"
3. Check if (first order **and** member) → "Double points"
Default: "No promotion"

## Retrieved Lessons
- Use "CNY 20 off" when both store-brand items (e) and subtotal ≥ CNY 200 (d) are true
- Apply "Free shipping" for weekend orders (f)
- Use "Double points" for first-time members (a **and** b)
- Default to "No promotion" when all conditions fail

## Execution Checklist
1. Check if order includes store-brand item (e) **and** subtotal ≥ CNY 200 (d):
   - Current state: e = false, d = true → condition fails
2. Check if order was placed on weekend (f):
   - Current state: f = false → condition fails
3. Check if first order (a) **and** member (b):
   - Current state: a = false, b = false → condition fails
4. If all conditions fail, apply default promotion:
   - Default: "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Ensure facts are explicitly checked (e.g., verify e = false)
- Default applies only when all conditions are false
- Cannot apply overlapping promotions
Current observations and environment feedback always override this skill.