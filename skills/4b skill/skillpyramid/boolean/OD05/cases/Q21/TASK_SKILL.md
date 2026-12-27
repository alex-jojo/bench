# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order conditions and weekend status, prioritizing "Free shipping" for weekend orders.

## Possible Strategies
1. Check if the customer is a Member (b = true) and placed via app (c = true). If true, apply "Double points".
2. Check if the order is placed on a weekend (f = true) and has a subtotal ≥ CNY 200 (d = true). If true, apply "Free shipping".
3. Check if the order includes a store-brand item (e = true) and has a subtotal ≥ CNY 200 (d = true). If true, apply "CNY 20 off".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- OD-od05-h17: Prioritizes "Free shipping" for weekend orders over "Double points".
- OD-od05-h13: Uses "Free shipping" for weekend orders and "CNY 20 off" for store-brand items with sufficient subtotal.
- OD-od05-h14: Applies "CNY 20 off" for store-brand items with sufficient subtotal, but only if not a weekend order.

## Execution Checklist
- Check if membership status is "Member" (b = true) and order is via app (c = true). If true, apply "Double points".
- Check if order is placed on Saturday/Sunday (f = true) and subtotal ≥ CNY 200 (d = true). If true, apply "Free shipping".
- Check if order includes store-brand item (e = true) and subtotal ≥ CNY 200 (d = true). If true, apply "CNY 20 off".
- If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order: "Double points" > "Free shipping" > "CNY 20 off" > "No promotion".
- "Free shipping" takes precedence over other promotions when applicable.
- Verify that all six facts (a–f) are used exactly once across conditions.
- Current observations and environment feedback always override this skill.