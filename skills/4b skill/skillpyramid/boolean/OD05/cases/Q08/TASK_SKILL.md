# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotions based on customer membership, order placement method, and other conditions, with prioritization of "Free shipping" for weekend orders.

## Possible Strategies
Evaluate conditions in order of a (first order), then b and c (member/app), then d and e (subtotal/store-brand). Apply first true condition; default otherwise.

## Retrieved Lessons
- OD-od05-h17: Double points for members via app, with free shipping for weekends.
- OD-od05-h14: CNY 20 off for store-brand items and subtotal ≥200, with weekend promotions taking precedence.
- OD-od05-h13: Member/app logic with free shipping for weekends.

## Execution Checklist
1. Check if the order is a first order (a = true). If true, apply "Double points".
2. If not, check if the customer is a member (b = true) and placed via app (c = true). If true, apply "Double points".
3. If not, check if the subtotal ≥ CNY 200 (d = true) and includes a store-brand item (e = true). If true, apply "CNY 20 off".
4. If not, check if the order is placed on a weekend (f = true). If true, apply "Free shipping".
5. If none of the above, apply "No promotion".

## Cautions
- "Free shipping" takes precedence over other promotions for weekend orders.
- Ensure facts are evaluated in order; avoid overwriting higher-priority conditions.
- Confirm the order day (f) and membership status (b) to ensure correct promotion application.
- Use the first true condition in the specified order; do not skip steps.