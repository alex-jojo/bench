# Promotion Decision Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on conditions related to order history, membership, channel, subtotal, product brands, and order day.

## Possible Strategies
Evaluate the order against the conditions in sequence: first order status, membership, channel, subtotal, product brand, and order day. The first true condition determines the promotion. If none are true, use the default "No promotion".

## Retrieved Lessons
- The first true condition among a, b, c, d, e, f determines the promotion.
- "Free shipping" is associated with orders placed on weekends (f).
- "CNY 20 off" is associated with specific combinations of conditions like (member + store-brand), (store-brand + weekend), (subtotal + weekend), or first-order.
- "No promotion" is the default when none of the conditions are met.

## Execution Checklist
1. Check if the order is a first order (a). If true, apply "CNY 20 off".
2. Check if the customer is a member (b). If true, apply "CNY 20 off".
3. Check if the order was placed through the app (c). If true, apply "CNY 20 off".
4. Check if the subtotal is at least CNY 200 (d). If true, apply "CNY 20 off".
5. Check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
6. Check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping".
7. If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure the order facts are evaluated in the correct sequence (a, b, c, d, e, f).
- Verify that the conditions are mapped correctly to the promotions based on the problem's structure.
- The default "No promotion" applies only when none of the conditions are met.
Current observations and environment feedback always override this skill.