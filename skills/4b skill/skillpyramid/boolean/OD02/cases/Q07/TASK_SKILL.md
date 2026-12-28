# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on three conditions evaluated in sequence, using the first true condition or the default if none apply.

## Possible Strategies
Evaluate the three conditions in order. Each condition uses two of the six facts (a-f), each used exactly once. The first true condition determines the promotion; otherwise, the default applies.

## Retrieved Lessons
- **OD-od02-h13**: If the first order (a) is true, the promotion is "Double points".
- **OD-od02-h14**: If the subtotal (d) and store-brand item (e) are both true, the promotion is "Double points".
- **OD-od02-h03**: If the store-brand item (e) is true, the promotion is "CNY 20 off", but feedback may override this.

## Execution Checklist
1. **Check Condition 1**: Evaluate if the first order (a) is true. If true, apply "Double points".
2. **Check Condition 2**: If a is false, evaluate if the subtotal (d) and store-brand item (e) are both true. If true, apply "Double points".
3. **Check Condition 3**: If the above are false, evaluate if the order includes a store-brand item (e) and was placed on a weekend (f). If true, apply "CNY 20 off".
4. **Default**: If none of the conditions are true, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order.
- Verify that each fact is used exactly once across the three conditions.
- Feedback overrides assumptions; always prioritize the first true condition.