# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the first true condition from a sequence of three conditions, with a default of "No promotion" if all conditions fail.

## Possible Strategies
1. Check if the customer is a first-time member (a) and has a membership (b) for "Double points".
2. Evaluate app usage (c) or subtotal threshold (d) for "CNY 20 off".
3. Confirm store-brand item (e) or weekend order (f) for "CNY 20 off".

## Retrieved Lessons
- **od-od01-h09**: Prioritize checking for first-time members (a) and membership (b) to apply "Double points".
- **od-od01-h20**: Evaluate membership (b) or subtotal threshold (d) first for "CNY 20 off".
- **cny-20-off-condition-check**: Sequentially check store-brand (e), subtotal (d), or weekend (f) for "CNY 20 off".

## Execution Checklist
1. **Check first-time member and membership (a AND b)**:
   - If true, apply "Double points".
2. **If false, check app usage (c) or subtotal threshold (d)**:
   - If true, apply "CNY 20 off".
3. **If false, check store-brand (e) or weekend order (f)**:
   - If true, apply "CNY 20 off".
4. **If all conditions fail, default to "No promotion"**.

## Cautions
- Ensure conditions are evaluated in the exact order specified.
- Verify subtotal calculation excludes shipping.
- Confirm product brands are explicitly stated as "Third-party brands only" or "store-brand item".
- Avoid combining conditions from different strategies unless explicitly allowed.