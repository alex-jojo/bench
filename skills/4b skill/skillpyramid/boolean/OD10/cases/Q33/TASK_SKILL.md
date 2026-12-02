# Promotion Eligibility Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on sequential conditions, defaulting to "No promotion" if none are met.

## Possible Strategies
Evaluate three conditions in order: 1) first order or store-brand item, 2) member status and subtotal ≥200, 3) weekend or app or store-brand. Use the first true condition; default to "No promotion" if all are false.

## Retrieved Lessons
- If membership is false (b) and subtotal ≥200 (d) but no other conditions are met, "CNY 20 off" does not apply (OD-od10-h03).
- If store-brand item (e), subtotal ≥200 (d), and weekend (f) are all true, "CNY 20 off" applies (OD-od10-h16).
- If none of the three conditions are met, default to "No promotion" (OD-od10-h01).

## Execution Checklist
1. Check if the order is a first order (a) or includes a store-brand item (e). If true, apply "Double points" (but this is not the case here).
2. Check if the customer is a member (b) and subtotal ≥200 (d). Since b is false, this condition is false.
3. Check if the order is on weekend (f) or placed via app (c) or includes store-brand item (e). All are false here.
4. Since all three conditions are false, apply the default "No promotion".

## Cautions
- Ensure facts are correctly mapped to conditions; avoid assuming missing facts.
- Verify that the order's facts (a, b, c, d, e, f) are evaluated in the correct sequence.
- The default applies only when none of the three conditions are met.