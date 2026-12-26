# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the evaluation of ordered conditions, applying the first true condition's associated label.

## Possible Strategies
1. Check if the customer's first order (`a = true`) is true.
2. If not, check if membership (`b = true`) or app placement (`c = true`) is true.
3. If not, check if the subtotal meets the threshold (`d = true`) or includes a store-brand item (`e = true`).
4. If none of the conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **OD-od07-h17**: Apply "CNY 20 off" if `a = true` is the first true condition.
- **CNY-20-off-promotion**: Apply "CNY 20 off" if `d = true` is the first true condition.
- **od07-h09**: Apply "CNY 20 off" if `b = true` or `c = true` is the first true condition.
- **OD-od07-h04**: Apply "CNY 20 off" if `e = true` is the first true condition.
- **OD-od07-h11**: Apply "Double points" if `b = true` and `f = true` are the first true conditions.

## Execution Checklist
1. **Check for first order (`a = true`)**:
   - If true, apply "CNY 20 off".
2. **If `a = false`, check for membership (`b = true`) or app placement (`c = true`)**:
   - If true, apply "CNY 20 off".
3. **If `a = false` and `b = false`/`c = false`, check for subtotal (`d = true`) or store-brand item (`e = true`)**:
   - If true, apply "CNY 20 off".
4. **If all conditions are false**, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order (`a → b/c → d/e/f`). Overlapping truths do not override earlier conditions.
- Weekend (`f = true`) only affects "Double points" if no prior conditions are met.
- Ensure accurate tracking of condition truth values to avoid incorrect promotions.