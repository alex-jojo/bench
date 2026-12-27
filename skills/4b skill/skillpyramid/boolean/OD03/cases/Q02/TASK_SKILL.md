# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on specific conditions and facts.

## Possible Strategies
Evaluate the three conditions in sequence. The first true condition determines the promotion. If none are true, use the default promotion.

## Retrieved Lessons
- If the order includes a store-brand item (e) and was placed through the app (c), the promotion is "CNY 20 off".
- If the order includes a store-brand item (e) and is a first-order (a), the promotion is "Double points".
- If the merchandise subtotal is at least CNY 200 (d) and includes a store-brand item (e), the promotion is "Free shipping".
- If none of the conditions apply, the default is "No promotion".

## Execution Checklist
1. Check if the order is a first-order (a): **False** (prior_completed_orders = 2).
2. Check if the order includes a store-brand item (e): **True** (product_brands = "Includes a store-brand item").
3. Check if the order was placed through the app (c): **True** (order_channel = "App").
4. Check if the merchandise subtotal is at least CNY 200 (d): **False** (subtotal = 86).
5. Check if the order was placed on Saturday or Sunday (f): **False** (order_day = "Wednesday").

**First true condition**: The order includes a store-brand item (e) and was placed through the app (c). This combination meets the condition for "CNY 20 off".

## Cautions
- Ensure conditions are evaluated in strict order.
- Verify that each fact is used exactly once across conditions.
- Current observations and environment feedback always override this skill.