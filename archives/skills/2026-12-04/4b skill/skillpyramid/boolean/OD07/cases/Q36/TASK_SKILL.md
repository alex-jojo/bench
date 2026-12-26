# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on the given conditions and facts.

## Possible Strategies
Evaluate the three conditions in order. The first true condition determines the promotion. If none are true, use the default.

## Retrieved Lessons
- If the order is placed via the app (c) and the subtotal is ≥200 (d), apply "CNY 20 off".
- If the customer is a member (b) and placed via the app (c), apply "CNY 20 off".
- If the order is placed on Saturday (f), apply "Free shipping".

## Execution Checklist
1. Check if the order is a first order (a): false (prior orders = 2)
2. Check if the order meets condition 2 (app and subtotal ≥200): true (c and d)
3. Apply "CNY 20 off" as the first true condition.

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify all facts are applied correctly.
- Current observations and environment feedback always override this skill.