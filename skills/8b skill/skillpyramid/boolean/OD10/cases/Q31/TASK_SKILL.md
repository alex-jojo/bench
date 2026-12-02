# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating three ordered conditions from the order's attributes and applying the first true condition's promotion. If all conditions are false, use the default promotion.

## Possible Strategies
1. Evaluate the order's attributes to identify which of the three conditions are true.
2. Apply the promotion associated with the first true condition.
3. If all conditions are false, use the default promotion "No promotion".

## Retrieved Lessons
- **od-od10-h03**: Apply "CNY 20 off" when both `a` (first order) and `b` (member) are true.
- **od-od10-h13**: Use sequential condition evaluation for first-order app users.
- **od-od10-h16**: Apply "CNY 20 off" if condition `d` (subtotal ≥ CNY 200) is met first.
- **od-od10-h02**: Determine promotion using ordered conditions like `(e AND f)` for "Free shipping".
- **od-od10-h06**: Sequential condition evaluation for promotions like "Double points" (when `a` or `b` is true).
- **od-od10-h15**: Use ordered conditions to determine promotions, prioritizing first-order and membership status.

## Execution Checklist
1. **Identify Conditions**:
   - Condition 1: `a AND b` → "CNY 20 off"
   - Condition 2: `c AND d` → "Double points"
   - Condition 3: `e OR f` → "Free shipping"
   - Default: "No promotion"
2. **Check Conditions in Order**:
   - Evaluate `a AND b` (first order and member status). If true, apply "CNY 20 off".
   - If false, check `c AND d` (app order and subtotal ≥ CNY 200). If true, apply "Double points".
   - If false, check `e OR f` (store-brand item or weekend order). If true, apply "Free shipping".
   - If all false, use default "No promotion".
3. **Apply Promotion**:
   - Confirm the promotion matches the first true condition or default.

## Cautions
- Ensure conditions are explicitly ordered as `(a AND b) → (c AND d) → (e OR f)`.
- Default "No promotion" is only used if all conditions fail.
- Feedback ruling out "Double points" confirms the first true condition was not related to membership or first-order status.
- Subtotal (d) is only relevant for conditions explicitly tied to it (e.g., `c AND d`).

Current observations and environment feedback always override this skill.