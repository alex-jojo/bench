# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's conditions and facts.

## Possible Strategies
1. Evaluate the three ordered conditions using the order's facts.
2. Identify the first true condition and map it to the corresponding promotion label.
3. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od08-h09**: Prior orders (a) and membership (b) are critical conditions. If a is true, the promotion is "Double points".
- **OD-od08-h20**: Conditions involving (a AND b) map to "Double points".
- **OD-od08-h16**: Conditions with (a AND e) or (b AND f) may trigger promotions. If all conditions are false, the default "No promotion" applies.
- **OD-od08-h07**: Subtotal (d) and store-brand (e) are key factors. If (c OR d) is true, it may map to "CNY 20 off" or "Free shipping".

## Execution Checklist
1. **Check Conditions**:
   - **Condition 1**: (b AND f) → Membership status is "Member" (true), order day is Wednesday (false) → false.
   - **Condition 2**: (c OR d) → Order via app (true) or subtotal ≥ CNY 200 (true) → true.
   - **Condition 3**: (e) → Store-brand item (true) → true.
2. **Map to Label**:
   - Since (c OR d) is the first true condition, map to "CNY 20 off" (for subtotal ≥ CNY 200) or "Free shipping" (for store-brand item).
3. **Default**: If all conditions are false, use "No promotion".

## Cautions
- Conditions must be evaluated in the exact specified order.
- The mapping between conditions and labels is inferred from historical patterns.
- Default "No promotion" applies only if all conditions are false.
- Prioritize checking (d) (subtotal ≥ CNY 200) and (e) (store-brand item) first, as they are critical for promotions.
- Feedback confirming "Double points" or other labels rules out alternative conditions.

Current observations and environment feedback always override this skill.