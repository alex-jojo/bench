# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on the given conditions and their priority.

## Possible Strategies
Evaluate the conditions in order of priority: first-order status (a), membership (b), app usage (c), subtotal (d), store-brand (e), and weekend (f). Apply the first true condition; otherwise, default to "No promotion".

## Retrieved Lessons
- **CNY-20-OFF-PROMOTION**: Conditions (b AND e), (e AND f), (d AND f), or (a) trigger "CNY 20 off".
- **OD-od07-h09**: First-order status (a) maps to "CNY 20 off".
- **OD-od07-h02**: Subtotal ≥ 200 (d) triggers "Free shipping" if no other conditions apply.
- **OD-od07-h14**: Weekend (f) triggers "Free shipping".

## Execution Checklist
1. **Check first-order status (a)**: If true, apply "CNY 20 off".
2. **Check membership (b)**: If true and store-brand (e) is true, apply "CNY 20 off".
3. **Check subtotal (d)**: If true and weekend (f) is true, apply "Free shipping".
4. **Check store-brand (e)**: If true and weekend (f) is true, apply "CNY 20 off".
5. **Check app usage (c)**: If true and weekend (f) is true, apply "Free shipping".
6. **Check weekend (f)**: If true, apply "Free shipping".
7. **Default**: If none of the above conditions are true, apply "No promotion".

## Cautions
- Ensure condition evaluation order is strictly followed.
- Prioritize facts that directly align with known promotion triggers.
- Verify that the order day (f) is checked for weekend conditions.
- Confirm that the subtotal (d) meets the threshold for "Free shipping".
- If the order includes a store-brand item (e) and is placed on a weekend (f), "CNY 20 off" may apply.
- The default "No promotion" applies only when none of the conditions are met.