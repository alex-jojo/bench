# Condition-Based Promotion Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points" (OD-od02-h13).
2. Check if the customer is a member (b). If true, apply "Double points" (OD-od02-h12).
3. Check if the order is placed via the app (c). If true, apply "Free shipping" (OD-od02-h12) if store-brand item (e) is present, or "No promotion" otherwise.
4. Check if the subtotal meets the threshold (d). If true, apply "CNY 20 off" (OD-od02-h10).
5. Check if the order includes a store-brand item (e). If true, apply "Double points" (OD-od02-h17).
6. Check if the order was placed on a weekend (f). If true, apply "Double points" (OD-od02-h11).

## Retrieved Lessons
- **OD-od02-h13**: "Double points" for first-order app users.
- **OD-od02-h12**: "Free shipping" for app + store-brand items.
- **OD-od02-h10**: "CNY 20 off" for subtotal ≥ 200.
- **OD-od02-h17**: "Double points" for store-brand items.
- **OD-od02-h11**: "Double points" for store-brand items on weekends.

## Execution Checklist
1. **Check first order (a)**: Prior orders = 2 → false.
2. **Check membership (b)**: "Regular customer" → false.
3. **Check app placement (c)**: true.
4. **Check subtotal (d)**: 86 < 200 → false.
5. **Check store-brand item (e)**: third-party brands only → false.
6. **Check weekend (f)**: Saturday → true.

**First true condition**: c (app) is true, but no specific promotion is defined for app alone. Next, check f (weekend) → true. However, "Double points" for weekend requires store-brand item (e), which is false. Thus, no condition meets the promotion criteria.

## Cautions
- Ensure facts are applied exactly once across conditions.
- Prioritize first true condition.
- Verify environment feedback overrides logic.
- If no conditions are true, default to "No promotion".