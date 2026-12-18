# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the order's conditions and the priority of evaluated facts.

## Possible Strategies
1. Check if the order meets the first condition (e.g., first-time customer, membership status, app purchase).
2. If false, check the second condition (e.g., subtotal threshold, store-brand item).
3. If false, check the third condition (e.g., weekend purchase).
4. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **od-od09-h06**: Use app placement (c) and store-brand item (e) conditions for "Double points".
- **od-od09-h13**: Prioritize store-brand item (e) or weekend (f) conditions for "CNY 20 off".
- **od09-h08**: Apply "CNY 20 off" when subtotal meets CNY 200 threshold (d) and is evaluated before other conditions.
- **od-od09-h09**: Use first-order (a), membership (b), and subtotal (d) conditions with "No promotion" as default.

## Execution Checklist
1. **Check Condition 1**: Evaluate if the order meets the first condition (e.g., first-time customer, membership, or subtotal threshold).
   - If true, apply the corresponding promotion.
2. **Check Condition 2**: If Condition 1 is false, evaluate the second condition (e.g., store-brand item or app placement).
   - If true, apply the corresponding promotion.
3. **Check Condition 3**: If Conditions 1 and 2 are false, evaluate the third condition (e.g., weekend purchase).
   - If true, apply the corresponding promotion.
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in the exact order specified.
- The default "No promotion" applies only if all three conditions are false.
- Store-brand item presence (e) is critical for some promotions.
- Ensure the correct mapping of conditions to promotions based on the evaluated facts.