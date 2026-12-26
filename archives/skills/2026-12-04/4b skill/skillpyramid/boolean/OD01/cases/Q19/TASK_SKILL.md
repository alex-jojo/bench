# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on the first true condition in the sequence: first order (Double points), member + app (Double points), subtotal + store-brand (Free shipping), or weekend (CNY 20 off). Defaults to "No promotion" if none apply.

## Possible Strategies
1. Check if the order is a first order (a) → apply "Double points".
2. If a is false, check if the customer is a member (b) and used the app (c) → apply "Double points".
3. If a and b/c are false, check if the subtotal meets threshold (d) and includes a store-brand item (e) → apply "Free shipping".
4. If none of the above, check if the order was placed on a weekend (f) → apply "CNY 20 off".
5. Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **OD-od01-h07**: Applies "Double points" when a (first order) or (b AND c) (member + app) is true.
- **OD-od01-h05**: Applies "CNY 20 off" when d (subtotal ≥ 200) is true.
- **OD-od01-h19**: Applies "Double points" when b (member) AND e (store-brand) is true.
- **OD-od01-h02**: Applies "CNY 20 off" when e (store-brand) AND f (weekend) is true.

## Execution Checklist
1. **Check first order (a)**: If true → apply "Double points".
2. **Check membership (b) AND app (c)**: If true → apply "Double points".
3. **Check subtotal (d) AND store-brand (e)**: If true → apply "Free shipping".
4. **Check weekend (f)**: If true → apply "CNY 20 off".
5. **Default**: Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order (a → b/c → d/e → f).
- Store-brand item (e) and weekend (f) are critical for specific promotions.
- "No promotion" applies only when all conditions fail.
- Prioritize the first true condition in the sequence.
- Verify that the order's attributes match the conditions exactly (e.g., "Third-party brands only" means e is false).