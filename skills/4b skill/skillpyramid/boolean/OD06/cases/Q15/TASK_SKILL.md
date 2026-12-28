# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order attributes and condition evaluation order.

## Possible Strategies
1. Check if order was placed on Saturday/Sunday (f)
2. Check if customer is member (b) and subtotal ≥ CNY 200 (d)
3. Check if order was placed through app (c) or is first order (a)
4. Default to "No promotion" if all conditions false

## Retrieved Lessons
- Order day (f) takes precedence over member status (b) and subtotal (d)
- Member status (b) and subtotal (d) together trigger "Double points"
- Order channel (c) or first order (a) trigger "CNY 20 off"

## Execution Checklist
Check order day:
- If Saturday/Sunday → "Free shipping"
Check member status and subtotal:
- If member and subtotal ≥ 200 → "Double points"
Check order channel or first order:
- If app or first order → "CNY 20 off"
Default:
- "No promotion"

## Cautions
- Conditions must be checked in strict sequence
- Ensure all six facts are used once across conditions
- Environment feedback always overrides this skill