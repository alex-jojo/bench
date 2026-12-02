# Promotion Evaluation Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion by evaluating conditions in the specified order and applying instance-specific rules.

## Possible Strategies
Evaluate conditions in the order d > e > f > a > b > c. If d (subtotal ≥ CNY 200) is true and app channel (c) is also true, apply "Double points". If d is true but c is false, apply "CNY 20 off". If f (weekend) is true and higher-priority conditions (d/e) are false, apply "Free shipping". Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **od-od02-h09**: "Double points" applies when app channel (c) and subtotal ≥ CNY 200 (d) are both true.
- **od-od02-h12**: "Free shipping" applies if weekend (f) is the first true condition after evaluating d/e.
- **od-od02-h07**: Condition evaluation order (d > e > f > a > b > c) determines promotion.

## Execution Checklist
1. **Check condition d**: Subtotal ≥ CNY 200 (218 CNY is true).
2. **Check condition c**: App channel (true).
3. If both d and c are true, apply **"Double points"**.
4. If d is true but c is false, apply **"CNY 20 off"**.
5. If d/e are false but f is true, apply **"Free shipping"**.
6. If all conditions fail, apply **"No promotion"**.

## Cautions
- Assumes condition evaluation order matches d > e > f > a > b > c.
- Requires exact condition syntax matching.
- "Free shipping" is explicitly ruled out by feedback if d/c are true.