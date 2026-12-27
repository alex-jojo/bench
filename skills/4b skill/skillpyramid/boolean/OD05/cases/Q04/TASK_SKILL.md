# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on order conditions and facts, following a priority order of conditions.

## Possible Strategies
1. Check if the order is placed on a weekend (f = true).
2. If not, check if the customer is a first-order customer (a = true), a member (b = true), and placed via the app (c = true).
3. If not, check if the merchandise subtotal is ≥ CNY 200 (d = true) and includes a store-brand item (e = true).
4. If none of the above, default to "No promotion".

## Retrieved Lessons
- "Free shipping" takes precedence for weekend orders (OD-od05-h17, OD-od05-h13).
- "Double points" for member via app (OD-od05-h17).
- "CNY 20 off" for subtotal ≥ 200 and store-brand item (OD-od05-h14).

## Execution Checklist
- Check if f (Saturday/Sunday) is true. If true, apply "Free shipping".
- Else, check if a (first order) is true. If true, apply "Double points".
- Else, check if b (member) and c (app) are true. If true, apply "Double points".
- Else, check if d (subtotal ≥ 200) and e (store-brand item) are true. If true, apply "CNY 20 off".
- Else, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order of priority (weekend first).
- Use environment feedback to override skill logic.
- Verify all facts are used exactly once across conditions.