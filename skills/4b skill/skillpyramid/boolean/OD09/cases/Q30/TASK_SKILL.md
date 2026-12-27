# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on order conditions, prioritizing first-order app users, store-brand items on Saturday, and membership with sufficient subtotal.

## Possible Strategies
1. Check if the customer is a first-time order (a) and placed via the app (c) → "Double points"
2. Check if the order includes a store-brand item (e) and was placed on Saturday (f) → "CNY 20 off"
3. Check if the subtotal is ≥ CNY 200 (d) and the customer is a member (b) → "CNY 20 off"
4. Default to "No promotion" if none of the above apply.

## Retrieved Lessons
- "Double points" for first-order app users (OD-od09-h10)
- "CNY 20 off" for store-brand + Saturday (OD-od09-h13)
- "CNY 20 off" for subtotal + membership (OD-od09-h16)

## Execution Checklist
- Check if `a` (first-order) is true and `c` (app) is true → "Double points"
- If false, check if `e` (store-brand) and `f` (Saturday) are true → "CNY 20 off"
- If false, check if `d` (subtotal ≥ 200) and `b` (member) are true → "CNY 20 off"
- If all are false, apply "No promotion"

## Cautions
- Ensure each fact (a, b, c, d, e, f) is used exactly once across conditions.
- Conditions must be evaluated in strict sequence.
- Current observations and environment feedback always override this skill.