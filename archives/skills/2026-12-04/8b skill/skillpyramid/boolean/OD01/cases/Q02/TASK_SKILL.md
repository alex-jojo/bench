# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on evaluated conditions in sequence. If all conditions are false, default to "No promotion".

## Possible Strategies
1. Check if the order includes a store-brand item (e) - this triggers "CNY 20 off".
2. If not, check if the subtotal meets the CNY 200 threshold (d) - also triggers "CNY 20 off".
3. If neither, check if the order was placed on a weekend (f) - triggers "Free shipping" if true.
4. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **cny-20-off-promotion**: Use condition evaluation for store-brand items (e), subtotal thresholds (d), or weekend orders (f).
- **od-od01-h20**: Prioritize membership status (b) or subtotal threshold (d) checks first.
- **cny-20-off-condition-check**: Sequential evaluation of store-brand (e), subtotal (d), and weekend (f) conditions.

## Execution Checklist
1. **Check store-brand item (e)**: The order includes a store-brand item (true). Apply "CNY 20 off".
2. **Verify conditions**: Since e is true, no further checks are needed.
3. **Select promotion**: Return "CNY 20 off" as the first true condition.

## Cautions
- Ensure conditions are evaluated in the correct order (e → d → f).
- Verify that the default option is used when all conditions are false.
- Be cautious of overlapping conditions across different promotion rules.