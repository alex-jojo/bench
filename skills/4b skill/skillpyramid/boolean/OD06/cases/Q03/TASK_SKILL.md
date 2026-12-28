# Determine Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on the customer's membership status, order channel, merchandise subtotal, and order day.

## Possible Strategies
Evaluate the order against the three conditions in sequence. Each condition combines one or more facts. The first true condition determines the promotion. If all three are false, use the default promotion.

## Retrieved Lessons
- If the customer is a member (b) and the subtotal is ≥ CNY 200 (d), "Double points" applies.
- If the order is placed on Saturday/Sunday (f) and the customer is a member (b), "Free shipping" applies.
- If the order is a first order (a), subtotal ≥ CNY 200 (d), and includes a store-brand item (e), "Free shipping" applies.
- If all three conditions are false, the default is "No promotion".

## Execution Checklist
1. Check if the customer is a member (b) and subtotal ≥ CNY 200 (d). If true, apply "Double points".
2. Check if the order is placed on Saturday/Sunday (f) and the customer is a member (b). If true, apply "Free shipping".
3. Check if the order is a first order (a), subtotal ≥ CNY 200 (d), and includes a store-brand item (e). If true, apply "Free shipping".
4. If none of the above, apply "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once across the three conditions.
- The order of conditions is critical; evaluate them in sequence.
- Current observations and environment feedback always override this skill.