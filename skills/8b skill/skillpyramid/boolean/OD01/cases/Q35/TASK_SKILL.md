# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a prioritized list of facts, or default to "No promotion" if none apply.

## Possible Strategies
1. Check if the order meets any of the prioritized conditions in sequence.
2. Apply the corresponding promotion for the first true condition.
3. Use "No promotion" as the default if all conditions are false.

## Retrieved Lessons
- **od-od01-h20**: Prioritize membership status (b), subtotal threshold (d), then store-brand check (e).
- **cny-20-off-condition-check**: Sequential evaluation of store-brand (e), subtotal (d), and weekend orders (f).
- **od-od01-h16**: Use condition evaluation for weekend orders (f) and subtotal thresholds (d).

## Execution Checklist
1. **Check membership status (b)**: The customer is a "Regular customer", so this is false.
2. **Check subtotal threshold (d)**: The subtotal is 86 CNY, which is below 200, so this is false.
3. **Check weekend order (f)**: The order was placed on Saturday, so this is true.
4. **Apply "CNY 20 off"** since weekend order (f) is the first true condition.
5. **If all conditions are false**, default to "No promotion".

## Cautions
- Conditions must be evaluated in the exact order specified.
- The default "No promotion" only applies if all three conditions are false.
- Ensure the order_day is correctly interpreted as Saturday or Sunday.