# Promotion Selection via Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on prioritized conditions from the order data.

## Possible Strategies
Evaluate the three prioritized conditions in sequence. The first true condition determines the promotion. If all are false, default to "No promotion".

## Retrieved Lessons
- **OD-od12-h17**: Prioritize conditions in order: first order (a) > CNY 20 off (b/c/d) > free shipping (d/e/f).
- **OD-od12-h08**: Apply "Double points" if first order (a) and membership (b) are true.
- **condition-evaluation-cny20off**: Use b, c, d in priority order for "CNY 20 off".
- **OD-od12-h10**: Evaluate store-brand (e) and weekend (f) for alternative promotions.

## Execution Checklist
1. **Check if the customer's first order (a)**:
   - If true, apply **"Double points"**.
2. **If a is false, evaluate CNY 20 off (b/c/d)**:
   - Use shared logic to check membership (b), app (c), or subtotal (d).
   - If any are true, apply **"CNY 20 off"**.
3. **If CNY 20 off is not applicable, check free shipping (d/e/f)**:
   - If subtotal (d), store-brand (e), or weekend (f) is true, apply **"Free shipping"**.
4. **If all conditions fail, default to "No promotion"**.

## Cautions
- Conditions must be evaluated in strict priority order: a > b/c/d > d/e/f.
- Store-brand (e) and weekend (f) logic only apply after CNY 20 off checks.
- Ensure accurate mapping of facts to conditions; avoid assuming condition structures not explicitly defined.

Current observations and environment feedback always override this skill.