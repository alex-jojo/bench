# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's conditions evaluated in sequence.

## Possible Strategies
Evaluate the three ordered conditions in sequence. The first true condition determines the promotion. If none are true, default to "No promotion".

## Retrieved Lessons
- **OD-od07-h09**: First-order customers (a = true) receive "CNY 20 off".
- **CNY-20-OFF-PROMOTION**: "CNY 20 off" applies to (b AND e), (e AND f), (d AND f), or a.
- **OD-od07-h14**: Saturday orders (f = true) receive "Free shipping".

## Execution Checklist
1. **Check if the order is a first order (a)**:
   - If `a = true`, apply **"CNY 20 off"**.
2. **Check if the customer is a member (b) and placed via app (c)**:
   - If `b = true` and `c = true`, apply **"CNY 20 off"**.
3. **Check if the subtotal ≥ 200 (d) and includes a store-brand item (e)**:
   - If `d = true` and `e = true`, apply **"CNY 20 off"**.
4. **If none of the above conditions are met**, apply **"No promotion"**.

## Cautions
- Ensure condition evaluation order is strictly followed (a → b AND c → d AND e).
- Verify that all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- "CNY 20 off" is the only promotion applicable to these conditions.
- "No promotion" applies only when none of the conditions are met.

Current observations and environment feedback always override this skill.