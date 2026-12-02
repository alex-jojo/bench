# Promotion Selection Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on predefined conditions related to order attributes.

## Possible Strategies
Evaluate the order's attributes against predefined conditions in sequence. The first true condition dictates the promotion. If none are true, the default promotion applies.

## Retrieved Lessons
- **OD-od05-h03**: The order has a merchandise subtotal of CNY 218 (≥200), triggering the "CNY 20 off" promotion. The customer is a member (b), but the first condition (a) is false. The order was placed via the website (c is false), and the order day is Wednesday (f is false). The three conditions are evaluated in order: a (false), then d (true), so "CNY 20 off" applies.
- **OD-od05-h05**: If the order meets d (subtotal ≥ CNY 200) and f (Saturday), apply "Free shipping". However, in this case, the order day is Wednesday, so f is false.
- **OD-od05-h09**: If the customer is a member (b) and their order is their first (a), the promotion is "Double points". However, in this case, the order is not the first (a is false).

## Execution Checklist
1. **Check condition a**: Is the customer's order their first?  
   - **False** (2 prior orders).
2. **Check condition d**: Is the merchandise subtotal ≥ CNY 200?  
   - **True** (218 CNY).
3. **Check condition f**: Is the order placed on Saturday or Sunday?  
   - **False** (Wednesday).
4. **Apply promotion**: Since condition d is true, apply "CNY 20 off".

## Cautions
- Ensure conditions are evaluated in the correct order (a → d → f).
- Verify that all facts are accounted for in the conditions and default.
- If the subtotal meets d but other conditions (like store-brand item) are false, "CNY 20 off" remains the correct promotion.