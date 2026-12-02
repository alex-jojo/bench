# Promotion Evaluation Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the three ordered conditions derived from the six facts (a-f) in sequence to determine the applicable promotion. If all conditions are false, use the default.

## Possible Strategies
1. Check if the customer's first order (a) is true. If yes, apply "Double points" if membership (b) is also true.
2. If a is false, evaluate membership (b) and app placement (c). If either is true, apply "CNY 20 off".
3. If b, c, and d are false, evaluate store-brand item (e) and weekend order (f). If either is true, apply "Free shipping".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **condition-evaluation-cny20off**: Prioritizes membership (b), app (c), and subtotal (d) for "CNY 20 off".
- **OD-od12-h10**: Uses store-brand (e) and weekend (f) as fallback conditions after checking b/c/d.
- **OD-od12-h08**: Links first-order (a) and membership (b) to "Double points".

## Execution Checklist
- **Check a (first order)**: If true, verify b (membership). If both are true, apply "Double points".
- **Check b (membership)**: If true, apply "CNY 20 off".
- **Check c (app placement)**: If true, apply "CNY 20 off".
- **Check d (subtotal ≥ CNY 200)**: If true, apply "CNY 20 off".
- **Check e (store-brand)**: If true, apply "Free shipping".
- **Check f (weekend)**: If true, apply "Free shipping".
- **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- "Free shipping" applies only if e or f is true and all higher-priority conditions (b/c/d) are false.
- "Double points" requires both a and b to be true.
- Feedback rules out incorrect labels, so verify alignment with task structure.